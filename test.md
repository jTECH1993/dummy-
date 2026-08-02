# Markdown Headings Practice & Guide  

Welcome to your Markdown headings practice guide! This document is designed to show you how headings work in Markdown, how they render, and the best practices for using them.  
dfdfddg
---

<div style="background-color:#0E0D45; padding:15px; border-radius:10px;">

# Welcome to Google Colab

This is a simple Markdown section inside a styled HTML div.<br>  
___

dfdfdfd

</div>

<div style="background-color:#1E293B; color:white; padding:20px; border-radius:12px;">

# 🚀 Welcome to Google Colab

This is a simple Markdown section inside a styled HTML div.

</div>

## 1. The Standard Syntax (ATX Headings)

The most common way to create headings is by using the hash symbol (`#`) at the start of a line. The number of hashes determines the heading level (from 1 to 6).

### Standard Examples

# Heading Level 1 (H1)

`# Heading Level 1 (H1)`  
*Usually used for the main title of the page/document. There should typically be only one H1 per page.*

## Heading Level 2 (H2)

`## Heading Level 2 (H2)`
*Used for major sections.*

### Heading Level 3 (H3)

`### Heading Level 3 (H3)`
*Used for sub-sections.*

#### Heading Level 4 (H4)

`#### Heading Level 4 (H4)`
*Used for further nested sections.*

##### Heading Level 5 (H5)

`##### Heading Level 5 (H5)`
*Rarely used, but available for deep nesting.*

###### Heading Level 6 (H6)

`###### Heading Level 6 (H6)`
*The smallest heading level.*

---

## 2. Alternative Syntax (Setext Headings)

Markdown also supports an alternative syntax for Level 1 and Level 2 headings. Instead of hashes, you underline the text on the next line.

### Level 1 (Underline with equals signs `=`)

Heading 1 Alt Style
===================

```markdown
Heading 1 Alt Style
===================
```

### Level 2 (Underline with hyphens `-`)

Heading 2 Alt Style
-------------------

```markdown
Heading 2 Alt Style
-------------------
```

---

## 3. Important Rules & Best Practices

1. **Always use a space:** You must put a space between the hashes (`#`) and the heading text.
   - **Correct:** `## This is a Heading`
   - **Incorrect:** `##This is not a heading (in some parsers)`

2. **Don't skip levels:** For good structure and accessibility, start with H1, then use H2, then H3. Avoid jumping from H2 straight to H4.
   - **Correct:** `H1 -> H2 -> H3 -> H2`
   - **Incorrect:** `H1 -> H4 -> H2`

3. **Heading IDs & Anchors:** In many Markdown environments (like GitHub), headings automatically get an ID based on their text (converted to lowercase, spaces replaced with hyphens). You can link to them like this:
   - [Go to Standard Syntax Section](#1-the-standard-syntax-atx-headings)
   - Code: `[Go to Standard Syntax Section](#1-the-standard-syntax-atx-headings)`

---

## 4. Your Turn to Practice

Try adding your own headings below this line. Change the text, add hashes, and observe how your Markdown previewer renders them!

### Practice Zone
<!-- Add your practice headings here! -->

## **Step 4: Access Online using Ngrok (For Demonstration / Mobile Testing)**

To easily share this app with instructors or test the responsive mobile design over the internet without configuring a cloud server:

1. Ensure the app is running locally (Step 2).

2. Open a new terminal and run:

   ```bash
   ngrok http 8000
   ```

3. Copy the generated `Forwarding` URL (e.g., `https://random-url.ngrok-free.app`) and open it on your smartphone!

>this is my first line
>> my second line
