# Margin notes, written in plain Markdown.
#
#   ==My postdoc says so.==[^1]          marks the words and hangs the note beside them
#   [^1]: He's not wrong.
#
#   [prompt injection](/glossary/#prompt-injection)
#                                        puts the glossary entry in the margin, once per page
#
#   ![A drone](/assets/photos/drone.jpg "Roughly one hard landing in.")
#                                        the quoted text becomes a caption
#
# Phones have no margin, so there a note goes back into the sentence, in brackets.
#
# The same file works out the index beside a long page, and how many minutes a post takes to read.
module Margin
  FOOTNOTE = %r{\s*<sup id="fnref:([^"]+)"[^>]*>.*?</sup>}m
  ENDNOTES = %r{<div class="footnotes".*?</div>}m
  TERM = %r{<a href="[^"]*/glossary/\#([\w-]+)">(.*?)</a>([,.;:!?)”]*)}m   # a comma stays with the word it follows
  LINK = %r{/glossary/\#([\w-]+)}
  MARKED = %r{==(?=\S)(.+?)(?<=\S)==}

  def self.note(html, extra = "")
    %(<span class="side#{extra}"><span class="par"> (</span>#{html}<span class="par">)</span></span>)
  end

  # width and height of a picture, read from the file, so the page does not jump while it loads
  def self.size(path)
    data = File.binread(path)
    return data[16, 8].unpack("N2") if data.start_with?("\x89PNG".b)

    at = 2
    while at < data.bytesize
      kind, length = data[at + 1].ord, data[at + 2, 2].unpack1("n")
      return data[at + 5, 4].unpack("n2").reverse if (0xC0..0xC3).cover?(kind)

      at += 2 + length
    end
  end

  def self.apply(html, site)
    notes = {}
    html[ENDNOTES].to_s.scan(%r{<li id="fn:([^"]+)"[^>]*>(.*?)</li>}m) do |id, body|
      notes[id] = body.gsub(%r{(?:&nbsp;|&#160;|[[:space:]])*<a href="#fnref.*?</a>}m, "").gsub(%r{</?p>}, "").strip
    end
    html = html.sub(ENDNOTES, "").gsub(FOOTNOTE) { note(notes[$1]) }.gsub(MARKED, '<mark>\1</mark>')

    markdown = site.find_converter_instance(Jekyll::Converters::Markdown)
    entries = site.data["glossary"].to_h { |g| [g["id"], g] }
    seen = {}
    html = html.gsub(TERM) do
      id, words, after = $1, $2, $3
      unless entries[id]
        Jekyll.logger.warn "Glossary:", "nothing called '#{id}' in _data/glossary.yml"
        next words + after
      end
      link = %(<a class="term" href="/glossary/##{id}">#{words}</a>#{after})
      next link if seen[id]

      seen[id] = true
      short = markdown.convert(entries[id]["short"]).gsub(%r{</?p>}, "").strip
      link + note("<b>#{entries[id]['term']}.</b> #{short}", " def")
    end

    html = html.gsub(%r{<img src="(/assets/[^"]+\.(?:png|jpe?g))"}) do
      src = $1
      width, height = size(File.join(site.source, src))
      %(<img src="#{src}" width="#{width}" height="#{height}" loading="lazy")
    end
    # a box that scrolls sideways has to be reachable from the keyboard
    html = html.gsub(/<pre(?=[ >])/, '<pre tabindex="0"')
    html.gsub(%r{<p>(<img [^>]*?)\s?title="([^"]+)"([^>]*>)</p>}m) { "<figure>#{$1} #{$3}<figcaption>#{$2}</figcaption></figure>" }
  end

  # The parts of a page, for the index beside it: the opening, then one for every heading, each with its length in words.
  def self.parts(html)
    first, *rest = html.split(/(?=<h[23] id=")/)
    small = rest.size <= 12                                     # a very long post lists only its main headings
    list = [{ "words" => count(first) }]
    rest.each do |part|
      _, level, id, short, title = *part.match(%r{\A<h([23]) id="([^"]+)"(?: data-short="([^"]+)")?>(.*?)</h\1>}m)
      if level == "2" || small
        list << { "id" => id, "title" => (short || title).gsub(%r{<span class="side.*?</span></span>|</?(?:a|mark|span)\b[^>]*>}m, ""), "sub" => level == "3", "words" => count(part) }
      else
        list.last["words"] += count(part)
      end
    end
    list
  end

  def self.count(html)
    [html.gsub(/<[^>]+>/, " ").split.size, 1].max
  end

  module Filter
    def margin(html)
      Margin.apply(html.to_s, @context.registers[:site])
    end

    def parts(html)
      Margin.parts(html.to_s)
    end

    def minutes(html)
      (Margin.count(html.to_s) / 220.0).ceil
    end
  end

  # The start of the first paragraph as plain words, for a post that has no description.
  def self.opening(markdown)
    first = markdown.split(/\n\s*\n/).find { |part| part =~ /\A\s*[[:alnum:]"'“‘=*_\[]/ && part !~ /\A\s*\[\^/ }.to_s
    words = first.gsub(/\[\^[^\]]+\]/, "").gsub(/\[([^\]]*)\]\([^)]*\)/, '\1').gsub(/==|[*_`]/, "").tr("'", "’").split
    words.first(28).join(" ") + (words.size > 28 ? "…" : "")
  end

  # Gives every glossary entry an id and a list of the pages that use the word, and every post a description.
  class Index < Jekyll::Generator
    def generate(site)
      site.posts.docs.each { |post| post.data["description"] ||= Margin.opening(post.content) }
      words = site.data["glossary"].sort_by { |g| g["term"].downcase }
      words.each { |g| g["id"] = Jekyll::Utils.slugify(g["term"]); g["used"] = [] }
      site.data["glossary"] = words
      (site.posts.docs.reverse + site.collections["papers"].docs + site.collections["projects"].docs).each do |doc|
        ids = doc.content.scan(LINK).flatten.uniq
        words.each { |g| g["used"] << { "title" => doc.data["short"] || doc.data["title"], "url" => doc.url } if ids.include?(g["id"]) }
      end
    end
  end
end

Liquid::Template.register_filter(Margin::Filter)

# Feed readers show posts away from the site, so links inside them need the full address.
Jekyll::Hooks.register :pages, :post_render do |page|
  page.output = page.output.gsub(%r{(href|src)="/(?!/)}, %(\\1="#{page.site.config['url']}/)) if page.url == "/feed.xml"
end

# ==words== in Markdown become highlighted words
Jekyll::Hooks.register [:documents, :pages], :post_convert do |doc|
  doc.content = doc.content.gsub(Margin::MARKED, '<mark>\1</mark>') if doc.path.to_s.end_with?(".md")
end
