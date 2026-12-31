-- Add the reader without replacing Quarto's navigation and built-in scripts.
local dir = pandoc.path.directory(PANDOC_SCRIPT_FILE)
local path = pandoc.path.join({dir, "xref.html"})
local pattern = "%[xref:([a-z][a-z0-9%-]*:[%w_%-]+)%]"

-- Resolve only literal prose, never code examples or TeX. One lookup per chapter.
local function bookrefs(doc)
  local keys, seen, has_math = {}, {}, false
  doc:walk({Math = function() has_math = true end, Str = function(s)
    for key in s.text:gmatch(pattern) do
      if not seen[key] then
        table.insert(keys, key)
        seen[key] = true
      end
    end
  end})
  if #keys == 0 then return doc end
  local exe = os.getenv("BOOK_PYTHON") or "python"
  local args = {pandoc.path.join({dir, "lookup.py"}), "--resolve"}
  local json = pandoc.pipe(exe, args, table.concat(keys, "\n"))
  local entries = pandoc.json.decode(json)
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
  if not has_math then
    for _, entry in pairs(entries) do
      if entry.html:find('class="math ', 1, true) then
        doc.blocks:insert(pandoc.Plain({pandoc.Span({pandoc.Math("InlineMath", "\\,")},
          pandoc.Attr("", {}, {hidden="hidden"}))}))
        break
      end
    end
  end
  doc.blocks:insert(pandoc.RawBlock("html",
    '<script type="application/json" id="book-external-data">' .. json .. '</script>'))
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
