# External skill audit — initial licence review

No external code is installed or executed. Licence review is not a security clearance. Pin upstream commits and inspect all scripts, dependencies, assets and network calls before installation. No paid APIs or commercial restrictions accepted without owner approval.

| Repository | Licence file blob SHA | Finding |
|---|---|---|
| https://github.com/haidrrrry/claude-remotion-skill | 656eca77b5aedacdbcd0d9ea3452a3cfd2a5f544 | MIT; priority 1 |
| https://github.com/bangtutorial/bang-motion | fd4c939a7fd6d6e277293fa36a85145309623aa3 | MIT; priority 1 |
| https://github.com/lintsinghua/paint-mv-skills | 813323a5b157cee7cd32a57ffa3b3adacb2fd672 | MIT wrapper; upstream PDoomVideo excluded from grant; hold |
| https://github.com/hi-nikola/hand-drawn-explainer-video-nikola | 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64 | Apache 2.0; candidate |
| https://github.com/Vincentwei1021/anything2explainer | 0674e76c53992e82024c1cbe9091ba643cd94d77 | PolyForm Noncommercial; exclude pending authorization |
| https://github.com/per-simmons/vox-explainer-skill | 62622fcc99d200f9aa093e0d651d108b50274f20 | MIT; candidate, exact match to promotional screenshot unconfirmed |

All six LICENSE files were retrieved directly through GitHub. Preserve upstream notices. Audit transitive dependencies and media separately. Next: inspect full source trees and skill instructions; vendor only reviewed files into .claude/skills on this branch, then test discovery and render MB001 prototype. Main remains untouched.
