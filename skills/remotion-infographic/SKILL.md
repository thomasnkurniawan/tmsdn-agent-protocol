---
name: remotion-infographic
description: "Create and render short vertical Remotion infographic videos from a topic or sourced facts. Use for Indonesian Reels, TikTok, or Shorts that need a finished MP4, editable React and TypeScript source, and a narration script ready for text-to-speech."
---

# Remotion Infographic

Turn a topic into a complete local video in one invocation. A topic is enough to start. Use any supplied facts, sources, audience, creative direction, audio assets, and output constraints. Default to a general Indonesian short-form audience and casual, direct Indonesian copy. The request for a finished video authorizes the local render. A preview-only or plan-only instruction overrides that default.

For story-driven briefs (rather than factual infographics), use [short-form storytelling](../short-form-storytelling/SKILL.md) for ideation and narrative beats. Its chosen duration, palette, and story structure override the infographic-specific defaults below; retain this skill's implementation, narration, caption, audio, rendering, and handoff checks.

## Research and storyboard

1. For factual infographics, build the story around 3–5 supported facts. For a narrative, use the chosen story and verify material claims instead. Check supplied claims against their sources. When the brief only gives a topic, research suitable facts using primary sources when available. Preserve the population, period, units, caveats, and magnitude of each claim. Replace unsupported draft claims with verified ones that serve the brief, or flag the exact gap if it prevents factual delivery. Record a direct source link for each fact in `storyboard.md`.
2. Before editing code, write `storyboard.md` with concise scene ranges, on-screen copy, the main visual, narration cues, and sources. Use start-inclusive, end-exclusive frame ranges. Show the short plan in a progress update and continue through implementation and rendering in the same invocation.
3. Save `narration.txt` as a single plain-text stream of spoken Indonesian. Use natural punctuation and write numbers, percentages, currencies, and abbreviations in forms the voice should pronounce. Keep the spoken copy separate from timestamps, source links, speaker instructions, and visual labels. Read it at a natural pace against the storyboard, including pauses and the CTA. Edit the copy to fit the duration.

## Composition

- Use React and TypeScript with an entry point and `<Composition />` in `Root.tsx`. Reuse the relevant Remotion project when the brief points to one. Otherwise, create a dedicated project folder in the active writable workspace. Use the installed Remotion creation and rendering skills when available.
- Default to 1080 × 1920, 30 fps, and 20–25 seconds (600–750 frames). Use 24 seconds (720 frames) when the brief leaves timing open. Base all scene placement on integer frame ranges.
- Keep content in typed props and `defaultProps` outside the visual components. Centralize timing and theme values. Implement `Hook`, `FactScene`, `Outro`, `AnimatedNumber`, and `Caption` as reusable components. Derive durations, transitions, and progress from the same timing data so content changes preserve frame alignment.
- Drive motion with `useCurrentFrame()`, `spring()`, `interpolate()`, and `<Sequence>`. Keep animation deterministic, including background particles if used. Do not use CSS transitions or animations.
- Keep essential content and captions within the 150 px top and 300 px bottom margins. Give text comfortable horizontal padding and check long labels on a phone-sized preview. Progress indicators and decorative motion can sit outside the essential-content area.
- Use `#0B0B12`, white, and up to two accents, `#FFE600` and `#00E5FF`, unless the brief specifies a palette. Use a heavy Inter, Poppins, or Montserrat face via `@remotion/google-fonts`. Keep the visuals bold and simple with one focal point at a time.

## Scene timing

- **Hook, frames 0–89.** Frame 0 shows the main visual and readable hook immediately. Use at most eight words, about 100–140 px, strong contrast, and no logo intro. Pick a sourced surprising number, provocative question, or surprising claim. Make the text slam in with a fast spring and slight overshoot from an already visible state. Add a restrained punch-in or shake, highlight one keyword, and keep subtle background motion. At frames 60–89, establish a question or promise the video can answer.
- **Body, frames 90–539.** Give each fact 3–4 seconds. In the default 15-second body, schedule five 90-frame scenes or split 450 frames across four scenes. With three facts, use three 120-frame scenes plus a 90-frame visual recap or lead-in that sets up the payoff without adding an unsupported claim. Use one idea per fact and one focal visual, such as a count-up, growing bar, progress ring, icon, or before-and-after comparison. Choose a visual that reflects the meaning of the data, including units and a fair baseline where applicable. Stagger elements by 3–5 frames, change the visual emphasis every 2–3 seconds, and use a short wipe, slide, or zoom of about eight frames within the scene timing. Show overall progress with a thin bar near the top.
- **Payoff and CTA, frame 540 through the end.** Answer the hook's open question and add a short, relevant CTA. Match the last visual to the first for a smooth loop. For a custom duration, adjust the body and closing ranges together while preserving the reading pace and an explicit payoff.
- **Captions.** Use large, high-contrast captions at the bottom of the safe area. Highlight the active word or phrase using the allocated narration cues. When audio is available, use actual timings for alignment. Without audio, use estimated scene cues for the visual-only render.

## Audio and export

- Always deliver `narration.txt`. Use supplied narration audio when provided. Generate AI narration only when the brief requests it or selects ElevenLabs. The default visual-only render can proceed with the available assets.
- When ElevenLabs is requested, use the connected official hosted ElevenLabs MCP. Use `creative_list_voices` with Indonesian (`id`) and a suitable narration use case to select an available voice. Call `creative_generate_speech` with `estimate_only` and one take to check credits, then generate once within the requested scope and budget. Reuse the flow returned by the estimate. Use the user-selected model if supplied, otherwise prefer a workspace-supported multilingual model. The user's request for one AI voice-over covers that generation. Poll the returned session via `creative_get_flow_run_status` and fetch the completed generation with `creative_get_generations` when needed. A polling or download failure does not justify another charged generation.
- Use the completed audio link promptly. Accept only HTTPS links to the official `elevenlabsusercontent.com` domain or its subdomains, including any redirect. Save a local audio asset and verify it with `ffprobe` or equivalent. Use returned word timestamps for caption highlights when present. Align scenes to the measured audio and keep the final take within the requested duration. Include the local narration audio in the handoff. If the connection, quota, or audio retrieval blocks narration, report the reason and continue with the narration text and a visual-only MP4 unless the user requires audio.
- Build optional `<Audio />` slots for voice-over, quiet music, and light whoosh or pop effects. Mount each only when an appropriate asset exists.
- Use `npx remotion studio` for interactive preview. Check the first frame, the payoff, the closing loop, and representative fact frames. Run the project's type check and use a non-interactive render with the actual composition ID.
- Export one compact MP4 with H.264 and `yuv420p` by default, keeping 1080 × 1920 at 30 fps. Start at CRF 24 and adjust compression if needed after checking text and chart clarity. If the user specifies a hard size cap, set and verify an appropriate bitrate instead of using CRF. Use another format only when requested or as a clearly identified viable fallback. An example command follows.

```bash
npx remotion render Infographic out/infographic.mp4 --codec=h264 --pixel-format=yuv420p --crf=24
```

- Verify the result exists and check its actual size, dimensions, frame rate, and duration with `ffprobe` or equivalent. If a render fails, diagnose the blocker and retry a permitted recovery. Report what was verified and which outputs are available if the blocker persists.

## Handoff

Link the rendered video, `narration.txt`, and `storyboard.md`. State the video's size, duration, and audio status. Include the editable project folder and component layout, the exact preview and render commands, and the files for changing facts, colors, or duration. Keep the narration file ready to paste into a text-to-speech tool without cleanup.
