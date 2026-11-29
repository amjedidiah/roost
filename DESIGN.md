---
name: roost
description: Never miss what your documents say is due. A dark, phone-first workspace with the same views on desktop.
colors:
  night: "#111111"
  card: "#1b1b1b"
  raised: "#262626"
  line: "#333333"
  text: "#f4f4f2"
  muted: "#a6a6a6"
  signal: "#ffd60a"
  paper: "#eee9dc"
  paper-edge: "#cfc3ad"
  paper-muted: "#544b3f"
  paper-shadow: "#000000b8"
  danger: "#ff8a7a"
  bright: "#ffffff"
typography:
  display:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "clamp(40px, 8vw, 64px)"
    fontWeight: 700
    lineHeight: 1.02
    letterSpacing: "-0.035em"
  section:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  agenda-title:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  agenda-title-wide:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "32px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.3
  lede:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.45
  item:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 700
    lineHeight: 1.35
  body:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
  small:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.45
  micro:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Helvetica, Arial, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "0.06em"
  mono:
    fontFamily: "ui-monospace, SF Mono, Menlo, Consolas, monospace"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "0.3em"
rounded:
  mark: "4px"
  sm: "10px"
  md: "14px"
  lg: "20px"
  full: "999px"
spacing:
  s1: "4px"
  s2: "8px"
  s3: "12px"
  s4: "16px"
  s5: "24px"
  s6: "32px"
  s7: "48px"
  s8: "64px"
components:
  button-primary:
    backgroundColor: "{colors.text}"
    textColor: "{colors.night}"
    rounded: "{rounded.sm}"
    padding: "0 24px"
    height: "52px"
  button-primary-disabled:
    backgroundColor: "{colors.raised}"
    textColor: "{colors.muted}"
  pill:
    backgroundColor: "transparent"
    textColor: "{colors.text}"
    rounded: "{rounded.full}"
    padding: "0 16px"
    height: "44px"
  field:
    backgroundColor: "{colors.night}"
    textColor: "{colors.text}"
    rounded: "{rounded.sm}"
    padding: "0 16px"
    height: "52px"
  card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: "24px"
  due-item:
    backgroundColor: "{colors.card}"
    textColor: "{colors.text}"
    typography: "{typography.item}"
    rounded: "{rounded.md}"
    padding: "16px"
  date-block:
    backgroundColor: "{colors.raised}"
    textColor: "{colors.text}"
    rounded: "{rounded.sm}"
  next-line:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.night}"
    rounded: "{rounded.mark}"
---

# Design System: roost

## Overview

**Creative North Star: "The Night Shelf"**

roost is a quiet shelf of your own papers, read at night, with white type and a single yellow mark on the next thing you must do. Every control uses plain words ("Add a document", "Check for changes", "Send me one now", "Delete my account").

The dates lead the page, alongside the tools for working with your documents. The bird idea lives only in the name. Dates come from fixed rules over the user's own words, and every item shows the file it came from.

The page is phone first. On wide screens, signed-in users can see upcoming dates and document controls side by side.

**Key Characteristics:**
- Near-black ground, off-white text, one grey for everything secondary.
- One self-hosted grotesk (Schibsted Grotesk) in two weights.
- Soft-cornered cards on the ground; no borders between cards, no shadows.
- Highlighter yellow on the next upcoming line only.
- Urgency shown by the form of a square mark plus a word, never by colour alone.

## Colors

Restrained: neutrals carry the page; yellow marks one line and a soft red marks lateness and destructive actions.

### Primary
- **Highlighter Yellow** (`signal`, #ffd60a): behind the next due-date label in Coming up, and behind the to-do in an answer. Also the text caret colour. Buttons and links use neutral colours.

### Neutral
- **Night** (`night`, #111111): the page ground; the text colour on the primary button and on the yellow highlight; the inside of input fields.
- **Card** (`card`, #1b1b1b): cards and list rows for due items, documents, reminders, account and the ask box.
- **Raised** (`raised`, #262626): surfaces inside a card: the date block, the answer facts, the off state of the switch, the usage bar track, a disabled primary button.
- **Line** (`line`, #333333): 1px borders on fields, pills, the demo note and the drop zone (dashed).
- **Bright** (`bright`, #ffffff): the primary button's hover fill, and nothing else.
- **Text** (`text`, #f4f4f2): primary text, the primary button fill, the switch when on, the usage bar fill, focus outlines.
- **Muted** (`muted`, #a6a6a6): labels, captions, tags, placeholders, secondary text. 7.8:1 on night, 7.1:1 on card and 6.2:1 on raised, so it passes AA at every size used.

### Semantic
- **Danger** (`danger`, #ff8a7a): error notes, the outline of an overdue date block, "Yes, remove" and the delete-account pills. Always paired with words.

### Named Rules
**The One Line Rule.** Yellow marks only the next thing to do: the first upcoming item in Coming up, or the to-do in an answer. A second yellow line on the screen would make both mean less.

**The Words First Rule.** Colour never carries meaning alone: overdue items say "Overdue by N days", urgency has a mark and a word, errors are sentences.

## Typography

**Display Font:** Schibsted Grotesk (with Helvetica Neue, Helvetica, Arial)
**Body Font:** Schibsted Grotesk
**Mono:** ui-monospace stack, for the 6-digit code field only

**Character:** a neo-grotesk set tight and bold at display size and plain at reading size. Self-hosted as one variable woff2 (weights 400–700, SIL OFL 1.1) in `web/assets/`.

### Hierarchy
- **Display** (700, clamp 40–64px, 1.02, -0.035em): the one signed-out headline.
- **Section** (700, 24px, -0.02em): section headings (Coming up, Your documents, Reminders, Ask about your documents, Your account). The lowercase mark in the top bar and the date number in a date block use the same size.
- **Title** (700, 20px): the sign-in dialog heading and empty-state headings.
- **Lede** (400, 18px, muted): the line under the headline; also the question text in the ask box.
- **Item** (700, 17px, 1.35): the line of a due item. Input fields use 17px at 400.
- **Body** (400, 16px, 1.5): running text and buttons.
- **Small** (400, 15px): notes under forms and the evidence quote in an answer.
- **Label** (400, 14px, muted): tags, usage, captions, the footer, link buttons.
- **Micro** (400, 12px, uppercase, 0.06em): month and weekday in the date block, the only uppercase text.

### Named Rules
**No Tabular Figures.** Figures stay proportional everywhere. In Schibsted Grotesk the `tnum` feature also widens `.` and `,`, which breaks sizes like "1.4 MB".

**The Two Weights Rule.** Only 400 and 700. Emphasis is weight or size, never italics.

## Layout

The landing page, dashboard and 404 page share a container up to 680px wide with at least 20px of space on each side. At 1000px and up, the container is up to 1184px wide with at least 32px on each side. A 4px-based spacing scale (4, 8, 12, 16, 24, 32, 48, 64) runs the page. Sections are 48px apart and cards in a list are 8px apart.

- **Signed out.** The slim sticky header keeps How it works and Sign in in view while scrolling. In-page links land below the header. The hero pairs the headline and Try roost button with an interactive example. Visitors can switch between a fictional lease and electricity bill to see the document excerpt and its plain-language reminder. The Powered by row uses provider logos sized for the dark background. The hero stacks on phones and sits side by side from 1000px wide. The steps, roadmap and footer follow. Sign in and Try roost open the same dialog with the email form and demo notice.
- **Signed in.** The roost mark, email and Sign out stay pinned at the top. The four workspace tabs sit just below that row on desktop. Below 640px, they sit in a fixed bottom bar with an icon and label for each tab. Coming up shows the agenda. Documents shows usage, forwarding instructions and the file list. Ask shows the question form and answer. Settings groups email reminders and account controls.
- **Add a document.** The Add a document buttons in Documents and the empty agenda open the device's file picker. On desktop, users can also drop a file into the upload area in Documents. Upload progress and results appear inline.
- **Loading.** Skeletons mark pending content and actions. Controls keep their original labels, and screen readers receive the loading status. Skeletons stay still when reduced motion is enabled.
- **Footer.** The footer sits at the bottom of short views and follows the content on longer ones. On phones it clears the bottom navigation.
- **Phones (480px and down):** form rows stack (field above a full-width button), the date column narrows to 52px.

The roadmap is a vertical timeline with Next and Later milestones. Each milestone has a phase label and a short description.

## Elevation & Depth

The workspace uses flat surfaces (night, card and raised) and spacing. The landing example uses a warm paper surface, offset shadows and CSS perspective to give the document and reminder depth.

### Named Rules
**The Three Grounds Rule.** Night is the page, card is a thing on the page, raised is a part of a thing. Never put a card on a card.

## Shapes

Soft corners on a fixed scale: 20px for big cards, 14px for list rows, 10px for fields, buttons and the date block, full rounding for pills, the switch and the usage bar, 4px for the yellow highlight. Lines are 1px. How it works pairs each step number with a muted outline icon. Urgency uses an 11px square in the current text colour.

## Components

### Buttons
- **Primary:** off-white fill, night text, 700, 52px tall, 10px corners ("Email me a code", "Add a document", "Ask"). Hover brightens to pure white, press scales to 98%; disabled turns raised with muted text and shows what is happening ("Sending…", "Signing in…").
- **Pill:** transparent with a 1px line border, full rounding, 44px tall ("Check for changes", "Send me one now", "Sign out"). Danger pills use the danger colour for text and, on hover, the border.
- **Link button:** 14px underlined text with a padded 44px tap area and an equal negative margin ("Remove", "Cancel", "Send a new code").

### Inputs / Fields
- **Field:** night inside a 1px line border, 52px tall, 10px corners; the border turns text-coloured on focus. The code field is mono with wide tracking.
- **Ask box:** a card with a 1px line border and 20px corners holding an auto-growing textarea and the Ask button. Enter asks; Shift+Enter adds a line.
- **Switch:** 52×32 track with a 44px hit area; off is raised with a muted knob, on is text with a night knob. It is a `button` with `role="switch"` and `aria-checked`.

### Due item (signature component)
An agenda row has a compact date block on the left. On the right it shows the exact line from the document, when it is due, urgency, the next step and the source file. Dividers separate items. The next upcoming item has a card background and a yellow due-date label. An overdue date block has a danger outline.

### Urgency mark
An 11px square: filled for Urgent, bottom half filled for Soon, open for Can wait. Always next to the word.

### Inline confirm
Destructive actions never open a dialog. The control is replaced in place by the question and two choices ("Remove? Yes, remove / Cancel", "Yes, delete everything / Cancel"); focus moves to the confirming button, and back to the original control on Cancel.

### Motion

On first opening the landing page, the example paper tilts slightly and settles once. The lease and bill examples crossfade in place over 340 ms. The incoming example briefly highlights the source date. In-page links scroll smoothly.

The sign-in dialog and backdrop fade in and out. Its email and code forms ease into place as the dialog changes height. New deadline and document rows fade in, and existing rows slide into their new positions. Answers, confirmations and status messages use a short fade with a small change in position. The usage bar grows with `transform: scaleX`. With reduced motion enabled, state changes and in-page navigation are immediate.

## Do's and Don'ts

### Do:
- **Do** use plain words a non-technical person would say for every label and button.
- **Do** show the file every date came from.
- **Do** render all document and email text with `textContent`; it is user content.
- **Do** keep touch targets 44px tall.
- **Do** confirm destructive actions inline, and say what will be lost.

### Don't:
- **Don't** add a second yellow line, coloured badges or gradients.
- **Don't** make it a chat: no bubbles, avatars or streamed prose.
- **Don't** draw birds, nests or twigs.
- **Don't** put a card inside a card, or add shadows.
- **Don't** use colour as the only signal for urgency, lateness or errors.
