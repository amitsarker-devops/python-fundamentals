# Markdown (.md) Writing Cheatsheet

---

## 1. Headings
# H1 (Main Title)
## H2 (Section)
### H3 (Sub-section)
#### H4
##### H5
###### H6

---

## 2. Text Formatting
*Italic* or _Italic_
**Bold** or __Bold__
***Bold and Italic***
~~Strikethrough~~
`Inline code`
==Highlight== *(Supported in some extended flavors like Obsidian/Typora)*

---

## 3. Lists

### Unordered List
- Item 1
- Item 2
  - Nested Item 2a
  - Nested Item 2b

### Ordered List
1. First item
2. Second item
   1. Sub-item 2.1
   2. Sub-item 2.2

### Task List (GitHub Flavored)
- [x] Completed task
- [ ] Incomplete task

---

## 4. Links & Images
[Link Text](https://example.com)
[Link with Hover Title](https://example.com "Hover Title")

![Alt Text for Image](https://example.com)

---

## 5. Blockquotes
> Single-line quote.
>
> Multi-paragraph quote.
>> Nested quote.

---

## 6. Code Blocks
Use three backticks (```) followed by the language name for syntax highlighting:

```python
def greet(name):
    return f"Hello, {name}!"
```

---

## 7. Tables
Use colons (`:`) to align columns (left, center, right).

| Left-Aligned | Center-Aligned | Right-Aligned |
| :--- | :---: | ---: |
| Row 1 Col 1 | Row 1 Col 2 | $100 |
| Row 2 Col 1 | Row 2 Col 2 | $250 |

---

## 8. Horizontal Rule (Divider)
Use three hyphens, asterisks, or underscores on a new line:
---

---

## 9. Escaping Special Characters
Use a backslash (`\`) before a character to display it literally instead of formatting it:
\*Not italic\*
\# Not a heading

---

## 10. Extended Syntax (GitHub / Modern Editors)

### Footnotes
Here is a sentence with a footnote.[^1]

[^1]: This is the footnote text.

### Callouts / Alerts (GitHub)
> [!NOTE]
> Useful information that users should know.

> [!WARNING]
> Urgent info that needs immediate user attention.

### Collapsible Section (HTML)
<details>
<summary>Click to expand</summary>

Hidden content goes here (leave a blank line after `</summary>`).
</details>
