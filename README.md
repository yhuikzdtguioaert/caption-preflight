# Caption Preflight

Catch overlapping subtitles before publishing a video. Check a batch of numbered UTF-8 SRT files locally with Python 3.9+. No uploads, installs or edits to your source files.

```sh
python3 captions.py example.srt
python3 captions.py first.srt second.srt > report.json
```

The included example deliberately fails: block 2 begins 100 ms before block 1 ends and runs too fast. Each JSON entry pairs the block position (starting at 1) with a review flag. Exit codes: 0 clean, 1 findings, 2 command or input error.

Flags malformed blocks, missing text, nonpositive durations, overlaps and reading speeds above 20 characters/second. This threshold is a heuristic: markup counts, overlapping speakers may be intentional, and the tool does not check the audio. Use standard `HH:MM:SS,mmm` timestamps without positioning metadata. Run tests from this folder with `python3 -m unittest`.

## Need a custom export?

[Preview a sample CSV report](sample-report.csv) based on the included synthetic clip. Block 2 starts at 1.9 seconds while the first subtitle stays on screen until 2.0 seconds. The spreadsheet shows both review items without copying the dialogue. This is an example of a custom report, not a CSV option in the free CLI.

**25 USDC fixed** for a custom batch report: one CSV layout, your reading-speed threshold, a reproducible synthetic example and one revision. **75 USDC fixed** for a GitHub Actions check with a summary and configurable failure rules for one repository. Agree on scope, timing and payment before work starts. AI-assisted development.

[Request a quote](https://github.com/yhuikzdtguioaert/caption-preflight/issues/new?title=Caption%20workflow%20request) with your editor, desired output and approximate file count. Issues are public: do not upload unpublished scripts, private footage, keys or payment details.
