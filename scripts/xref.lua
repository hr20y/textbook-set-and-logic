-- Add the reader without replacing Quarto's navigation and built-in scripts.
local dir = pandoc.path.directory(PANDOC_SCRIPT_FILE)
local path = pandoc.path.join({dir, "xref.html"})
local pattern = "%[xref:([a-z][a-z0-9%-]*:[%w_%-]+)%]"
local types = {def=true, thm=true, prp=true, lem=true, cor=true,
               exm=true, eq=true, fig=true, tbl=true}

-- Keep Pandoc's inline nodes (especially Math) intact. This filter runs AFTER
-- Quarto processes citations, but BEFORE the book resolves chapter paths.
local function phrase(link, collect)
  local id = link.target:match("^@([%w_%-]+)$")
  local book, item = link.target:match("^xref:([a-z][a-z0-9%-]*):([%w_%-]+)$")
  if not id and not book then return end
  local kind = (id or item):match("^([a-z]+)%-[%w_%-]+$")
  if not types[kind] then return end
  link.classes:insert("book-phrase")
  if book then
    local key = book .. ":" .. item
    collect(key)
    link.attributes["data-book-ref"] = key
    link.target = "#book-xref"
  else
    link.target = "#" .. id
    -- Quarto resolves a direct child with this class and rewrites its parent's
    -- href. An inert data block keeps the number out of Quarto's search index.
    link.content:insert(pandoc.RawInline("html",
      '<script type="text/plain" class="quarto-unresolved-ref" data-ref-number>' ..
      id .. '</script>'))
  end
  return link
end

-- Resolve only literal prose, never code examples or TeX. One lookup per chapter.
local function bookrefs(doc)
  local keys, seen, has_math = {}, {}, false
  local function collect(key)
    if not seen[key] then
      table.insert(keys, key)
      seen[key] = true
    end
  end
  local has_local = false
  doc = doc:walk({
    Math = function() has_math = true end,
    Str = function(s)
      for key in s.text:gmatch(pattern) do collect(key) end
    end,
    Link = function(link)
      local result = phrase(link, collect)
      if result and not result.attributes["data-book-ref"] then has_local = true end
      return result
    end
  })
  if #keys == 0 and not has_local then return doc end
  local entries, json = {}, nil
  if #keys > 0 then
    local exe = os.getenv("BOOK_PYTHON") or "python"
    local args = {pandoc.path.join({dir, "lookup.py"}), "--resolve"}
    json = pandoc.pipe(exe, args, table.concat(keys, "\n"))
    entries = pandoc.json.decode(json)
  end
  doc = doc:walk({Str = function(s)
    local at, out = 1, {}
    for first, key, after in s.text:gmatch("()" .. pattern .. "()") do
      if first > at then table.insert(out, pandoc.Str(s.text:sub(at, first - 1))) end
      local label = entries[key].label:gsub("&","&amp;"):gsub("<","&lt;"):gsub(">","&gt;")
      table.insert(out, pandoc.RawInline("html",
        '<a href="#book-xref" class="book-ref" data-book-ref="' .. key .. '">' .. label .. '</a>'))
      at = after
    end
    if at == 1 then return nil end
    if at <= #s.text then table.insert(out, pandoc.Str(s.text:sub(at))) end
    return out
  end})
  -- Pandoc otherwise omits the math renderer in a chapter with math only in popups.
  local needs_math = has_local
  for _, entry in pairs(entries) do
    if entry.html:find('class="math ', 1, true) then needs_math = true end
  end
  if not has_math and needs_math then
    doc.blocks:insert(pandoc.Plain({pandoc.Span({pandoc.Math("InlineMath", "\\,")},
      pandoc.Attr("", {}, {hidden="hidden"}))}))
  end
  if json then
    doc.blocks:insert(pandoc.RawBlock("html",
      '<script type="application/json" id="book-external-data">' .. json .. '</script>'))
  end
  return doc
end

function Pandoc(doc)
  if FORMAT:match("html") then
    doc = bookrefs(doc)
    local file = assert(io.open(path, "r"))
    doc.blocks:insert(pandoc.RawBlock("html", file:read("*a")))
    file:close()
  end
  return doc
end
