function Div(el)
  if el.classes:includes('refs') then
    if FORMAT:match('latex') then
      local out = {pandoc.RawBlock('latex','\\begin{hangparas}{1.5em}{1}\\small')}
      for _,b in ipairs(el.content) do table.insert(out,b) end
      table.insert(out, pandoc.RawBlock('latex','\\end{hangparas}'))
      return out
    elseif FORMAT:match('docx') then
      el.attributes['custom-style']='Bibliography'
      return el
    end
  end
end
