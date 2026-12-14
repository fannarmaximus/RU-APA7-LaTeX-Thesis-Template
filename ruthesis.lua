-- =============================================================================
-- ruthesis.lua — Lua code of ruthesis.cls, read with \directlua{require("ruthesis")}
-- =============================================================================

-- Line breaks after en and em dashes. pdfTeX can break a line after the dash that
-- -- or --- makes. LuaTeX cannot: the font makes the dash from the hyphens only
-- after the possible breaks are found, so a compound such as
-- project--programme--portfolio was one unbreakable word and ran into the margin.
-- This puts the break back after an en or em dash that runs into the next word, at
-- \exhyphenpenalty as in pdfTeX. A number range such as 12--15 stays together.
local GLYPH, KERN, PENALTY = node.id("glyph"), node.id("kern"), node.id("penalty")
local EN_DASH, EM_DASH = 0x2013, 0x2014

-- The glyph next to n in the given direction ("next" or "prev"), past one kern.
local function neighbour(n, direction)
  local m = n[direction]
  if m and m.id == KERN then m = m[direction] end
  return m
end

local function is_digit(n)
  return n ~= nil and n.id == GLYPH and n.char >= 0x30 and n.char <= 0x39
end

local function dash_breaks(head)
  for n in node.traverse_id(GLYPH, head) do
    if n.char == EN_DASH or n.char == EM_DASH then
      local after = neighbour(n, "next")
      if after and after.id == GLYPH and not (is_digit(neighbour(n, "prev")) and is_digit(after)) then
        local p = node.new(PENALTY)
        p.penalty = tex.exhyphenpenalty
        head = node.insert_after(head, n, p)
      end
    end
  end
  return head
end

luatexbase.add_to_callback("pre_linebreak_filter", dash_breaks, "ruthesis.dashbreak")
