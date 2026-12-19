---
name: copilot-app-video-builder
description: Build complete applications and polished product/demo videos with GitHub Copilot. Use when a request requires app implementation plus matching video assets, narration, animation, editing, or a recorded demo. Covers requirements, implementation, visual assets, captions, export, and verification.
---

# Copilot App and Video Builder

Use this skill when one task combines software development with video creation or when the final deliverable is an app demo, launch video, walkthrough, or tutorial.

## Workflow

1. **Clarify the deliverable**
   - Identify the app stack, target platform, and whether video means screen recording, generated media, a demo, or a montage.
   - Confirm or infer the aspect ratio and platform: 16:9 for YouTube/presentations, 9:16 for short-form, 1:1 only when explicitly requested.
   - State assumptions briefly if the user did not provide constraints.

2. **Build the application**
   - Inspect the repository and follow existing framework, naming, testing, and styling conventions.
   - Implement the smallest complete vertical slice before decorative work.
   - Keep credentials and secrets out of source files.
   - Make the app responsive and accessible, including keyboard navigation and visible focus states.
   - Add or update focused tests for changed behavior.

3. **Prepare video assets**
   - Create a shot plan from the finished UI: purpose of each shot, duration, on-screen text, camera/motion, and narration.
   - Prefer real app recordings for accurate UI demos.
   - Use generated visual or b-roll assets only when they support the story and do not misrepresent product behavior.
   - Keep text concise, readable, and synchronized with the narration.
   - Avoid copyrighted music, logos, or footage unless the user supplies or licenses them.

4. **Record or generate**
   - Use deterministic timings and a consistent resolution.
   - Record at the target aspect ratio or capture a wider source and crop safely.
   - Hide personal data, test data, debug panels, and unfinished states.
   - Keep the demo flow aligned with the app's real interactions.

5. **Edit and export**
   - Use a single start/end transition style and a consistent visual hierarchy.
   - Include:
     - a brief hook
     - concise value proposition
     - 3-5 real feature demonstrations
     - clear call to action
   - Add a downloadable or embedded transcript and subtitles for narrated videos.
   - Export a high-quality master and platform-appropriate derivative.

6. **Verify**
   - Test the app, including the exact workflow shown in the video.
   - Inspect representative frames at the final resolution.
   - Confirm that no UI clipping, text overflow, secrets, placeholders, or accidental debug information appear.
   - Run the repository's smallest relevant test/lint/build command.

## Shot Plan

Use this structure before editing:

```text
Shot 1 — Hook (0-3s)
Visual:
Narration/caption:
On-screen text:

Shot 2 — Problem (3-8s)
Visual:
Narration/caption:
On-screen text:

Shot 3 — Solution/demo (8-20s)
Visual:
Narration/caption:
On-screen text:

Shot 4 — Call to action (final 3-5s)
Visual:
Narration/caption:
On-screen text:
```

## Prompt Template

When generating or editing a visual clip, write:

```text
Create a [duration] second [16:9 or 9:16] shot of [subject/action].
Context: [real product context or source footage].
Camera: [wide/close-up/pan/zoom/static].
Pacing: [slow/medium/energetic].
Visual style: [clean, realistic, cinematic, product-led].
Must preserve: [brand colors, UI labels, character identity, source behavior].
Avoid: [distorted text, extra controls, false UI states, logos, watermarks].
```

Generated footage must never show invented product functionality. Label or remove impossible UI states before publishing.

## App Quality Gate

Before delivery, check:

- The primary journey completes without errors.
- Loading, empty, error, and success states are intentional.
- Forms validate and show useful errors.
- No API keys or secrets are exposed to clients.
- Responsive layouts do not clip at common viewport sizes.
- The repository builds and relevant tests pass.

## Video Quality Gate

Before delivery, check:

- First frame communicates the subject immediately.
- Captions and narration match the on-screen actions.
- No clip contradicts the actual app behavior.
- The target export has the correct resolution, frame rate, codec, and duration.
- The master and any short-form derivative are both present.
- The final output contains no unfinished placeholders or leaked credentials.

## Deliverables

Return or preserve the following when applicable:

- implementation files and tests
- a short-shot plan or script
- source recording or generated assets
- subtitles/transcript
- master video
- platform-specific export
- a concise handoff describing commands used and remaining manual steps
