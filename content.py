"""200 paired article subjects and messages, sourced from Hacker News & tech/science news on 2026-12-27."""

import random

MESSAGES = (
    (
        'Aurora Feed: tracking geomagnetic storms in real time',
        'Aurora Feed aggregates solar wind and geomagnetic telemetry into a compact real-time feed for aurora watchers and radio operators. It pairs short-term Kp indices with location-aware visibility cues.'
        "\n\n"
        'https://axxzywastaken.github.io/aurora-feed/',
    ),
    (
        'Pulling up the ladder, locking down the future',
        'Josh Strange examines how regulatory capture and rising compliance costs can entrench incumbents in software and AI. The post argues that well-intentioned rules often make it harder for smaller builders to compete.'
        "\n\n"
        'https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/',
    ),
    (
        'Parsing JSON directly on GPUs with JSON Huang',
        'This write-up introduces JSON Huang, a GPU-accelerated approach to parsing structured JSON data in parallel. It walks through the data-parallel state transitions and benchmarks where GPU parsing pays off over CPU libraries.'
        "\n\n"
        'http://chunkofcoal.com/posts/gpu-json/',
    ),
    (
        'Anatomy of an SMB1 arbitrary code execution bug',
        'Echo.ls walks through a low-level SMB1 memory-safety issue that can lead to remote code execution. The analysis details the packet layout, parser assumptions, and mitigation options for legacy file-sharing deployments.'
        "\n\n"
        'https://echo.ls/smb1-ace/',
    ),
    (
        'New cryptanalysis paper posted to IACR ePrint',
        'A newly uploaded IACR ePrint manuscript (2026/3595) presents fresh cryptanalytic findings posted for peer review. Cryptographers are examining the assumptions and practical implications for deployed primitives.'
        "\n\n"
        'https://eprint.iacr.org/2026/3595',
    ),
    (
        'Notes on arithmetic tensor geometry',
        'Dan Piponi explores the connections between arithmetic, tensors, and geometric intuition in a concise mathematical essay. He walks through worked examples showing how tensor diagrams simplify algebraic identities.'
        "\n\n"
        'http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html',
    ),
    (
        'AI in 2050: three obsessions and a utopia',
        'The Royal Society published an opinion piece imagining how artificial intelligence could reshape society by 2050. Rather than extrapolating one headline trend, it compares three competing cultural narratives against a calmer long-term scenario.'
        "\n\n"
        'https://royalsociety.org/opinions/2026/12/ai-in-2050-three-obsessions-and-a-utopia/',
    ),
    (
        'How much global EUV capacity goes to Nvidia AI chips',
        "Epoch AI estimates the share of global extreme ultraviolet lithography capacity dedicated to Nvidia's AI accelerators. The analysis tracks how rapidly frontier GPU manufacturing has scaled since 2023."
        "\n\n"
        'https://epoch.ai/data-insights/nvidia-euv-capacity-share',
    ),
    (
        'Tinyapps.org: classic utilities under 1.44 MB',
        'Tinyapps.org continues to maintain a curated directory of lightweight, single-purpose utilities small enough to fit on a floppy disk. It remains a handy reference for minimal tools with few dependencies.'
        "\n\n"
        'https://tinyapps.org/',
    ),
    (
        '40th Chaos Communication Congress kicks off',
        "The Chaos Computer Club's annual congress (40C3) brings together security researchers, hardware hackers, and policy advocates for talks and workshops. The start page links to the schedule, tracks, and live streams."
        "\n\n"
        'https://events.ccc.de/congress/2026/infos/startpage.html',
    ),
    (
        'Why open-source maintenance feels strained in 2026',
        "Kerrick's essay looks at the gap between commercial reliance on open-source software and sustainable funding for maintainers. It outlines practical habits teams can adopt to reduce burnout across shared dependencies."
        "\n\n"
        'https://kerrick.blog/articles/2026/open-source-is-broken/',
    ),
    (
        'Want My MTV: preserving classic music television',
        'Want My MTV archives memories, metadata, and programming history from early music television. The project captures how curated visual broadcasts shaped music discovery before streaming algorithms.'
        "\n\n"
        'https://wantmymtv.org/',
    ),
    (
        'Asahi Linux progress report for kernel 7.4',
        'The Asahi Linux team shared an updated progress report covering driver work, hardware enablement, and upstreaming efforts around Linux 7.4. The post highlights ongoing improvements for Apple Silicon desktops and laptops.'
        "\n\n"
        'https://asahilinux.org/2026/12/progress-report-7-4/',
    ),
    (
        'Recent science findings reported on ScienceDaily',
        'ScienceDaily summarized a new peer-reviewed study covering emerging research methods and experimental findings. The digest links back to the original university press release and journal reference.'
        "\n\n"
        'https://www.sciencedaily.com/releases/2026/12/261220230524.htm',
    ),
    (
        'An approachable guide to FM synthesis',
        'Spencer Salazar explains frequency modulation synthesis from first principles, covering carriers, modulators, and harmonic sidebands. Audio concepts are paired with clear intuition for how simple operators yield rich timbres.'
        "\n\n"
        'https://blog.spencersalazar.com/archive/frequency-modulation-synthesis/',
    ),
    (
        'Revisiting multimedia patents for MPEG-1, MPEG-2, and MPEG-4',
        'Jean-Baptiste Kempf takes a closer look at the patent landscape surrounding foundational MPEG video standards. The post notes what has expired, what still affects implementers, and why patent timelines matter for open-source codecs.'
        "\n\n"
        'https://jbkempf.com/blog/2026/multimedia-patents-mpeg-1-2-4/',
    ),
    (
        'A video worth watching on music and technology',
        'A widely shared YouTube video on Hacker News covers a thoughtful breakdown of craft, sound, and engineering. Worth saving for a short break if you enjoy deep-dive explainers.'
        "\n\n"
        'https://www.youtube.com/watch?v=C0heNYbhG3s',
    ),
    (
        'Court orders record labels to pay after dropping piracy suit',
        'TorrentFreak reports on the legal fallout after major record labels attempted to exit a long-running piracy lawsuit against Grande. The ruling requires the plaintiffs to cover substantial legal fees.'
        "\n\n"
        'https://torrentfreak.com/record-labels-tried-to-walk-away-from-grande-piracy-lawsuit-now-they-must-pay/',
    ),
    (
        'A Pulitzer Center investigation into sovereign impunity',
        'The Pulitzer Center published a long-form investigation examining how a fugitive leveraged capital and political connections in West Africa. The piece follows the money trail across multiple jurisdictions.'
        "\n\n"
        'https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country',
    ),
    (
        'Jucheware: everyday software of North Korean IT workers',
        'A 40C3 talk examines the desktop utilities, chat clients, and operational tools used by North Korean remote IT workers. The presentation focuses on observable artifacts and software provenance rather than speculation.'
        "\n\n"
        'https://media.ccc.de/v/40c3-3595-jucheware-inside-the-everyday-software-of-north-korean-it-workers',
    ),
    (
        'Financial Times on rising AI debt insurance costs',
        'The Financial Times reports that the cost of insuring debt tied to AI infrastructure has climbed to a record high. Investors are watching capital expenditure commitments closely against near-term revenue.'
        "\n\n"
        'https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de',
    ),
    (
        'Packing arbitrary shapes with procedural floral patterns',
        'MIT Media Lab showcases a generative geometry project that fills irregular 2D regions with non-overlapping botanical motifs. The technique balances aesthetic spacing with deterministic layout constraints.'
        "\n\n"
        'https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/',
    ),
    (
        'Four days trying to synthesize believable mouse movement',
        'Sylvestre shares notes from an experiment attempting to replicate natural human cursor trajectories. Subtle micro-corrections, velocity curves, and pauses turn out to be harder to fake convincingly than they look.'
        "\n\n"
        'https://sylvestre.dev/blog/human-mouse-movement',
    ),
    (
        'Low-level notes on Zen 3 predictive store forwarding',
        'Hexrat.cc takes a close look at predictive store forwarding behavior on AMD Zen 3 processors. Using small microbenchmarks, the post highlights when speculative forwarding helps and where edge cases stall.'
        "\n\n"
        'https://hexrat.cc/pages/blog/2026_12_23',
    ),
    (
        'A playful deep dive into Parquet quirks',
        "This short blog post pokes fun at some surprising edge cases inside Apache Parquet schemas and tooling. It's a quick read for anyone who spends time wrangling columnar data pipelines."
        "\n\n"
        'https://blog.leiysky.dev/untitled-parquet-joke/',
    ),
    (
        'Tailremote: WebRTC desktop streaming on a floppy',
        'Tailremote packages a minimal WebRTC-based remote desktop tool small enough to fit on a classic floppy disk. The repository highlights how much modern browser protocols can do with minimal wrapper code.'
        "\n\n"
        'https://github.com/LewisOrton/tailremote',
    ),
    (
        "dav1d 1.6.0 'Concorde' AV1 decoder released",
        "VideoLAN's dav1d AV1 decoder reached version 1.6.0, bringing further assembly optimizations and reliability improvements. The release notes outline performance gains across x86 and ARM targets."
        "\n\n"
        'https://jbkempf.com/blog/2026/dav1d-1.6.0/',
    ),
    (
        'The AI avalanche reshaping mathematics',
        'Quanta Magazine surveys a wave of AI-assisted proofs and counterexamples released across major research labs in December 2026. Mathematicians are grappling with how to verify massive machine-generated formalizations.'
        "\n\n"
        'https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/',
    ),
    (
        'Large meta-review of what actually reduces crime',
        'Researchers at the University of Maryland released a wide-ranging meta-review synthesizing decades of criminology studies. The summary separates interventions backed by consistent evidence from those with mixed results.'
        "\n\n"
        'https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and',
    ),
    (
        'Windows 3.1 source code resurfaces online',
        'OSNews reports on the apparent leak of historical Windows 3.1 source files, drawing curiosity from retrocomputing enthusiasts. Software historians note what early codebases reveal about 16-bit memory and UI engineering.'
        "\n\n"
        'https://www.osnews.com/story/147188/windows-3-1-source-code-leaked/',
    ),
    (
        'Colin Percival on security and building Tarsnap',
        'In an interview with SaaS Mag, Tarsnap creator Colin Percival reflects on pragmatic security engineering, FreeBSD maintenance, and why incentives matter more than exhortations when fixing bugs.'
        "\n\n"
        'https://www.saasmag.com/you-cant-force-people-to-fix-things-colin-percival-tarsnap/',
    ),
    (
        "Japan's word of the year reflects AI job anxiety",
        "Nippon.com looks at the cultural resonance behind Japan's 2026 word of the year, centered on automation-driven job displacement. The piece puts the buzzword in context alongside labor trends."
        "\n\n"
        'https://www.nippon.com/en/articles/-/58275',
    ),
    (
        'Dither: exploring a minimal creative language',
        'Dither-lang is a compact web-hosted programming language playground focused on expressive experimentation. It offers an easy way to tinker with syntax and visual output directly in the browser.'
        "\n\n"
        'https://dither-lang.netlify.app/',
    ),
    (
        'Intel details GPU D270 plans for frontier AI models',
        'Intel published newsroom details on its D270 accelerator aimed at large-scale AI training and inference workloads. The announcement outlines memory bandwidth targets and ecosystem software support.'
        "\n\n"
        'https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html',
    ),
    (
        'How quickly frontier AI shrinks to laptop-sized models',
        'Epoch AI tracks the lag between frontier model capabilities and open-weight models small enough to run on consumer laptops. Their analysis places that gap at roughly 11 months under current efficiency trends.'
        "\n\n"
        'https://epoch.ai/data-insights/laptop-open-models-eci-gap',
    ),
    (
        'An archive of British pirate radio stations',
        "UK Pirate Radio catalogues broadcasts, station histories, and ephemera from independent offshore and rooftop radio projects. It's a fascinating snapshot of DIY media culture."
        "\n\n"
        'https://ukpirateradio.co.uk/',
    ),
    (
        'Mach vs. Planck on whether reality exists without us',
        'Aeon revisits the classic philosophical clash between Ernst Mach and Max Planck over empiricism, atoms, and physical realism. The debate still echoes in modern discussions of quantum measurement.'
        "\n\n"
        'https://aeon.co/essays/mach-vs-planck-the-feud-over-whether-reality-exists-without-us',
    ),
    (
        'Preprint on the strong Birch and Swinnerton-Dyer conjecture',
        'An OpenAI math repository posted a December 25 preprint addressing the strong Birch and Swinnerton-Dyer conjecture for elliptic curves over the rationals. Mathematicians are scrutinizing the formal structure and claims.'
        "\n\n"
        'https://github.com/openai/math/tree/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026',
    ),
    (
        'The mascot blocking automated scrapers from websites',
        'Keyspace.blog profiles the quirky visual identity behind Anubis, a proof-of-work gate deployed by many self-hosted sites to slow aggressive crawlers. The post explores both the humor and the usability trade-offs.'
        "\n\n"
        'https://www.keyspace.blog/p/the-anime-girl-protecting-websites',
    ),
    (
        'Why the P-85 epiano2 sound has its signature bark',
        "Jeff Kaufman investigates the acoustics and synthesis details that give the Yamaha P-85's electric piano patch its punchy attack. The breakdown compares harmonic response across velocity layers."
        "\n\n"
        'https://www.jefftk.com/p/how-does-the-p-85-epiano2-bark',
    ),
    (
        'MASS: Music Assistant Shelf Selector',
        'Beyondtheveg shares a neat hardware/software project that turns a physical shelf selector into an interface for Music Assistant. It blends tactile home automation with self-hosted audio.'
        "\n\n"
        'https://beyondtheveg.co.uk/mass/',
    ),
    (
        'Google DeepMind details cryptanalysis safeguards for Gemini',
        'DeepMind outlined dedicated guardrails aimed at preventing Gemini models from assisting with attacks against widely deployed cryptography. The team notes it will continue tuning filters to limit false-positive refusals.'
        "\n\n"
        'https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/',
    ),
    (
        'ArcaOS keeps the OS/2 lineage alive',
        "Arca Noae's ArcaOS maintains a modern commercial continuation of OS/2 for specialized industrial and legacy deployments. The overview details current hardware compatibility and driver support."
        "\n\n"
        'https://www.arcanoae.com/arcaos/',
    ),
    (
        'New retrocomputing notes from PCjs',
        "PCjs posted a late-December update detailing emulation work and historical PC software preservation. It's a rewarding stop for anyone curious about early IBM-compatible internals."
        "\n\n"
        'https://www.pcjs.org/blog/2026/12/21/',
    ),
    (
        'Obsidian looks back on its 2026 milestones',
        'The Obsidian team published a year-in-review summarizing major app improvements, plugin ecosystem growth, and sync updates throughout 2026. It also hints at priorities heading into 2027.'
        "\n\n"
        'https://obsidian.md/2026/',
    ),
    (
        'Researchers investigate iridescence in bird feathers',
        'Friedrich-Alexander-Universität Erlangen-Nürnberg reports on optical structures that give bird plumage its shifting iridescent colors. The findings could inspire pigment-free structural coatings.'
        "\n\n"
        'https://www.fau.eu/2026/12/news/dem-schillern-der-vogelfedern-auf-der-spur/',
    ),
    (
        'How SickKids is using AI to assist radiologists',
        "CBC News looks at how Toronto's Hospital for Sick Children is deploying AI triage tools alongside radiologists to manage imaging backlogs. Clinicians emphasize human oversight and measurable wait-time impacts."
        "\n\n"
        'https://www.cbc.ca/news/health/ai-sickkids-hospital-wait-times-radiologists-9.7471581',
    ),
    (
        'Testing buffer overflow detection in Qwen3-32B',
        'A LessWrong experiment probes how reliably Qwen3-32B identifies buffer overflow vulnerabilities across synthetic C samples. The write-up separates genuine pattern recognition from brittle prompt sensitivity.'
        "\n\n"
        'https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b',
    ),
    (
        'Doppio: tooling from the Lean prover ecosystem',
        "The Lean prover project's Doppio page highlights experimental tooling built around formal verification workflows. It's geared toward researchers and developers exploring proof assistants."
        "\n\n"
        'https://leanprover.github.io/doppio/',
    ),
    (
        'Architectural ambition and authoritarian politics',
        'The Atlantic examines the psychology and legacy of monumental building projects used to project state power. The essay connects mid-century design ambitions to how cities live with their footprints today.'
        "\n\n"
        'https://www.theatlantic.com/ideas/2026/04/hitlers-edifice-complex/686662/',
    ),
    (
        'The craft behind Chinese puzzle balls',
        "Wikipedia's entry on Chinese puzzle balls traces how artisans carve nested concentric spheres from a single solid block. Each inner layer rotates freely without any seam or assembly joint."
        "\n\n"
        'https://en.wikipedia.org/wiki/Chinese_puzzle_ball',
    ),
    (
        'WorldFlow: research project overview',
        'WorldFlow presents an academic project exploring structured modeling and generation workflows. The companion page summarizes key methods, demos, and open evaluation results.'
        "\n\n"
        'https://tianxingwu.github.io/pages/WorldFlow/',
    ),
    (
        'Proxmox VE spiceterm flaw exposes host root risk',
        "StepSecurity documented CVE-2026-157312 affecting Proxmox VE's spiceterm console component. The advisory explains how container console users could escalate to host root and which versions carry the fix."
        "\n\n"
        'https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root',
    ),
    (
        'Apollo projects US AI compute will quintuple by 2028',
        "Apollo's Daily Spark briefing charts rapid expansion in planned US data-center compute capacity through 2028. It pairs demand projections with the power and capital constraints facing builders."
        "\n\n"
        'https://www.apollo.com/wealth/insights-news/insights/daily-spark/us-ai-compute-to-more-than-quintuple-by-2028',
    ),
    (
        '2026 was the year AI pace-quitting became a thing',
        'TechCrunch tracks a wave of researchers leaving top AI labs over safety concerns and development speed. The report looks at how public exits reshaped policy conversations in 2026.'
        "\n\n"
        'https://techcrunch.com/2026/12/25/2026-was-the-year-ai-pace-quitting-became-a-thing/',
    ),
    (
        'Engineers reflect on building the Saturn V',
        'Smithsonian Magazine revisits firsthand accounts from the teams who designed and tested the Saturn V rocket. The oral history captures both the manufacturing grit and the high-stakes schedule pressures of Apollo.'
        "\n\n"
        'https://www.smithsonianmag.com/air-space-magazine/we-built-saturn-v-180964759/',
    ),
    (
        'FTLC: exploring a fast C/C++ compiler project',
        'Rysana introduces FTLC, an experimental compiler aimed at dramatically cutting C/C++ build times. The write-up discusses trade-offs between compilation speed, diagnostics, and optimization passes.'
        "\n\n"
        'https://rysana.com/ftlc',
    ),
    (
        "Exit polls in Serbia's presidential election",
        "The Guardian reports on early exit-poll projections from Serbia's presidential vote. The coverage outlines voter turnout, key campaign issues, and reactions from opposition parties."
        "\n\n"
        'https://www.theguardian.com/world/2026/dec/27/serbias-saicic-set-to-win-presidential-election-exit-polls-suggest',
    ),
    (
        'A deep dive into ARM Jazelle bytecode execution',
        "Fractalfir unpacks Jazelle, ARM's unusual hardware extension designed to accelerate Java bytecode directly in silicon. The post traces how it worked in early mobile chips and why JIT compilers eventually won."
        "\n\n"
        'https://fractalfir.github.io/generated_html/jazelle.html',
    ),
    (
        "London's facial recognition cameras stir privacy debate",
        'CNN examines the expanding footprint of live facial recognition cameras across London. Supporters emphasize crime deterrence while civil-liberties groups question accuracy and oversight.'
        "\n\n"
        'https://www.cnn.com/2026/12/24/europe/london-facial-recognition-cameras-surveillance-intl-gbr',
    ),
    (
        'Project Skymetal: incrementally porting Bazel to Rust',
        'A Bazel GitHub issue outlines Project Skymetal, a long-term plan to incrementally port parts of Bazel from Java to Rust. The thread covers interoperability boundaries and performance goals.'
        "\n\n"
        'https://github.com/bazelbuild/bazel/issues/32824',
    ),
    (
        'How an unmerged PR led to a push to main',
        "Threat.exposed breaks down a subtle CI/CD permission bug in oh-my-pi that allowed an unmerged pull request to push changes to the main branch. It's a useful reminder to audit workflow token scopes."
        "\n\n"
        'https://threat.exposed/pushing-to-main-from-an-unmerged-pr-in-oh-my-pi',
    ),
    (
        'Examining Anubis default configurations',
        "Hackerdude.tech reviews common pitfalls and trade-offs in Anubis's out-of-the-box setup for protecting web apps from bots. The post suggests practical tweaks for reducing false positives."
        "\n\n"
        'https://hackerdude.tech/vault/Anubis/',
    ),
    (
        'Kioxia awarded grant for radiation-resilient LEO SSDs',
        'EE Times Asia reports that Kioxia received a grant to develop self-recovering solid-state storage engineered for low Earth orbit. Space-grade flash must tolerate cosmic radiation and thermal swings.'
        "\n\n"
        'https://www.eetasia.com/kioxia-receives-grant-to-develop-self-recovering-ssd-technology-for-low-earth-orbit/',
    ),
    (
        'Classic Traffic: visualizing vintage web traffic',
        "Classic Traffic presents a lightweight visualization exploring classic traffic patterns and simulation ideas. It's a neat interactive detour for fans of systems modeling."
        "\n\n"
        'https://classictraffic.fyi/',
    ),
    (
        'Shellvetica: typography meets the command line',
        "Eieio.games introduces Shellvetica, a playful project blending crisp editorial typography with terminal aesthetics. It's worth a quick look if you appreciate creative web experiments."
        "\n\n"
        'https://eieio.games/shellvetica/',
    ),
    (
        'The engineering behind German Holzhausen woodpiles',
        'Slate looks at the centuries-old Holzhausen technique for stacking firewood into circular, self-ventilating domes. Beyond aesthetics, the geometry sheds rain and accelerates seasoning.'
        "\n\n"
        'https://slate.com/life/2026/01/holzhausen-woodpile-stack-house-german-scandinavian.html',
    ),
    (
        'Radioactive metal removal pill passes first human trial',
        'Michigan Medicine reports that an experimental oral pill designed to bind and remove radioactive metals was well tolerated in an initial human safety trial. Researchers hope it could improve emergency preparedness.'
        "\n\n"
        'https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial',
    ),
    (
        'BART: a fast routing table library in Go',
        "Gaissmai's BART repository implements a memory-efficient routing table based on balanced routing trees for IPv4 and IPv6 lookups. Benchmarks highlight low allocation overhead."
        "\n\n"
        'https://gaissmai.github.io/bart/',
    ),
    (
        'A small open-source Schedule C CSV categorizer',
        "This GitHub tool helps solo operators sort exported CSV expenses into Schedule C categories locally. It's a practical example of keeping lightweight bookkeeping scripts transparent and auditable."
        "\n\n"
        'https://github.com/CARSONBOO/2026-schedule-c-csv-categorizer',
    ),
    (
        'An experiment in healing fragmented attention',
        'The Atlantic shares a podcast episode exploring practical strategies for rebuilding sustained focus in a notification-heavy world. The conversation mixes neuroscience research with everyday habits.'
        "\n\n"
        'https://www.theatlantic.com/podcasts/2026/08/an-experiment-in-healing-attention/688319/',
    ),
    (
        'Freenet 1.0 announcement',
        'The Freenet project announced its 1.0 milestone, marking a major architectural evolution toward decentralized, peer-to-peer communication and hosting. The release outlines what changed from earlier branches.'
        "\n\n"
        'https://freenet.org/about/news/freenet-1-0/',
    ),
    (
        'Mutation testing concepts with Stryker Mutator',
        "Stryker Mutator's documentation explains how mutation testing measures test-suite effectiveness by injecting small faults into code. It covers setup patterns across JavaScript, .NET, and Scala."
        "\n\n"
        'https://stryker-mutator.io/docs/',
    ),
    (
        'CosyAI explores cooperative self-hosting',
        'CosyAI outlines a cooperative model for pooling infrastructure so small groups can self-host AI tools without running everything solo. The write-up discusses governance, privacy, and shared hardware costs.'
        "\n\n"
        'https://cosyai.org/cooperative-self-hosting/',
    ),
    (
        'Ratspace: an independent web experiment',
        "Ratspace.io offers a quirky, minimalist online space showcasing indie web design. It's a refreshing change of pace from homogenized modern templates."
        "\n\n"
        'https://ratspace.io/',
    ),
    (
        "The bitter lesson of biology: compute isn't everything",
        'Aaron Feller argues that biological discovery resists brute-force scaling in ways language modeling did not. Data scarcity, messy physical experiments, and wet-lab bottlenecks still set the pace.'
        "\n\n"
        'https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology',
    ),
    (
        'Google adds guardrails against Gemini cryptanalysis',
        "TechCrunch covers Google's decision to restrict Gemini from helping weaken widely used encryption schemes. The company acknowledged some benign math and security prompts could be caught while filters are tuned."
        "\n\n"
        'https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/',
    ),
    (
        'OSmates: exploring shared operating system tools',
        'OSmates.com highlights a lightweight project centered on desktop and OS experimentation. It reflects the continuing hobbyist interest in customizable computing environments.'
        "\n\n"
        'https://osmates.com/',
    ),
    (
        'Standout consumer gadgets tested in 2026',
        "The Guardian's consumer tech editor rounds up the year's standout devices, from lower-cost laptops and slim smart rings to repairable phones and battery rules shaped by EU regulation."
        "\n\n"
        'https://www.theguardian.com/technology/2026/dec/27/best-gadgets-2026-apple-macbook-neo-oura-ring-5',
    ),
    (
        'Open-source AI backers organize for Washington policy',
        'Semafor reports that open-source AI advocates are coordinating a more formal lobbying presence in Washington. Debates center on export controls, liability frameworks, and access to compute.'
        "\n\n"
        'https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight',
    ),
    (
        'Shrincs: a compact open-source utility on GitHub',
        'Shrincs is a small repository published by yuvadm exploring streamlined tooling. Its minimal footprint makes it easy to inspect and adapt in minutes.'
        "\n\n"
        'https://github.com/yuvadm/shrincs',
    ),
    (
        'Why milk comes in bags in parts of Canada',
        "CBC's Cost of Living revisits the quirky history and economics behind bagged milk in eastern Canada. Metric conversion, dairy regulations, and packaging costs all played a part."
        "\n\n"
        'https://www.cbc.ca/radio/costofliving/we-answer-your-burning-questions-about-things-like-milk-bags-tariffs-condo-insurance-and-printer-cartridges-1.5409407/here-s-why-milk-comes-in-bags-in-parts-of-canada-1.5409420',
    ),
    (
        'The history and myths behind wearing a kilt',
        'BBC Travel looks at the folklore and actual etiquette surrounding Scottish kilts. Historians trace how military tradition, clan revival, and modern humor shaped the cliché.'
        "\n\n"
        'https://www.bbc.com/travel/article/20261217-do-scots-really-wear-nothing-under-their-kilts',
    ),
    (
        "December's Cold Moon was the biggest supermoon since 2018",
        "The Guardian captured photos and astronomical context for December's full Cold Moon, the closest full moon to Earth of 2026. Skywatchers across Europe saw clear views on Christmas Eve."
        "\n\n"
        'https://www.theguardian.com/science/2026/dec/24/supermoon-cold-moon-christmas-eve-sky-largest-since-2018',
    ),
    (
        'Open-source AI defense initiative launches',
        'OSAI Defense outlines collaborative efforts focused on open defensive security tooling for AI systems. The site details shared benchmarks, threat models, and community participation.'
        "\n\n"
        'https://osaidefense.org/',
    ),
    (
        'End of an era for a long-running software project',
        'High Caffeine Content reflects on sunsetting a chapter of independent software work. The post offers a candid look at product longevity, changing platforms, and knowing when to move on.'
        "\n\n"
        'https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era',
    ),
    (
        'Moonotype: a font that executes Lua code',
        "Moonotype explores embedding a Lua runtime inside a font, pushing typographic programmability into surprising territory. It's equal parts playful art project and systems-engineering curiosity."
        "\n\n"
        'https://moonotype.jross.dev/',
    ),
    (
        'Practical reflections on DNSSEC deployment',
        'Ralf Jung shares technical notes on DNSSEC validation, operational pitfalls, and why cryptographic integrity at the DNS layer still involves subtle edge cases. The post balances ideals with real-world maintenance.'
        "\n\n"
        'https://www.ralfj.de/blog/2026/12/22/dnssec.html',
    ),
    (
        'TSMC reportedly explores 3D capacitorless memory',
        'TrendForce reports that TSMC is investigating vertical stacking and capacitorless memory designs as part of a broader 3D foundry roadmap. Such approaches could ease bandwidth bottlenecks in dense compute packages.'
        "\n\n"
        'https://www.trendforce.com/news/2026/12/21/news-tsmc-reportedly-explores-3d-memory-foundry-role-through-capacitorless-designs-and-vertical-stacking/',
    ),
    (
        'Pebble mosaic uncovered at Mieza in Greece',
        "Archaeology Magazine covers the discovery of a well-preserved pebble mosaic at the ancient site of Mieza, famously linked to Aristotle's tutoring of Alexander the Great. Excavators are analyzing the craftsmanship and iconography."
        "\n\n"
        'https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/',
    ),
    (
        'New research preprint published on arXiv (2606.12683)',
        'An arXiv preprint highlights recent technical work shared ahead of formal journal publication. The abstract outlines methodology, datasets, and key empirical comparisons.'
        "\n\n"
        'https://arxiv.org/abs/2606.12683',
    ),
    (
        'Data stories exploring presidential speeches',
        'João Tomé visualizes vocabulary shifts, cadence, and recurring themes across historic presidential addresses. The interactive format makes long-term rhetorical patterns easy to spot.'
        "\n\n"
        'https://joaotome.com/data-stories/presidents-speeches/',
    ),
    (
        'Roughly Here: locating you from network delay alone',
        "Roughly Here demonstrates how round-trip latency measurements across distributed probes can estimate a visitor's approximate location without GPS or IP geolocation databases. It's a crisp lesson in network physics."
        "\n\n"
        'https://roughlyhere.com/',
    ),
    (
        'Measuring lunar orientation from simple observations',
        "Xnn.ch shares a neat research note on calculating the Moon's apparent orientation across latitude and time. The math bridges everyday skywatching with orbital geometry."
        "\n\n"
        'https://xnn.ch/research/lunar-orientation/',
    ),
    (
        'Classic arXiv preprint revisited by readers',
        'An older arXiv paper (1507.05724) resurfaced on Hacker News, sparking fresh discussion about how foundational ideas age as hardware and tooling evolve.'
        "\n\n"
        'https://arxiv.org/abs/1507.05724',
    ),
    (
        'Flat liquid lenses built with nanoparticles',
        'New Atlas profiles a flat optical lens design that tunes focus using nanoparticle suspensions rather than bulky moving glass. The concept targets compact cameras and wearable optics.'
        "\n\n"
        'https://newatlas.com/photography/flat-liquid-lens-nanoparticles/',
    ),
    (
        "How AI changed work in 2026, and where it didn't",
        "The Guardian's TechScape looks back on a year of bold predictions about AI and employment. While workflows shifted across many teams, broad labor displacement proved slower and more uneven than headlines suggested."
        "\n\n"
        'https://www.theguardian.com/technology/2026/dec/21/ai-changes-work-jobs',
    ),
    (
        'Mistral Vibe sandbox access notification',
        "Hacked.com summarizes a security notice regarding sandbox access in Mistral's Vibe product. The report outlines what users were advised to check and the remediation steps taken."
        "\n\n"
        'https://hacked.com/news/mistral-vibe-sandbox-access-notification/',
    ),
    (
        'Community warning on Opus 5.6 project checks',
        'A widely upvoted Reddit thread advises developers using Opus 5.6 to cross-check sensitive project outputs and skills with a secondary provider. Replies compare failure modes and verification habits.'
        "\n\n"
        'https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/',
    ),
    (
        'IETF 125 slides on Happy Eyeballs v3 in Firefox',
        "Slides from IETF 125 detail Firefox's work on Happy Eyeballs v3 for faster, more resilient dual-stack connection racing. The deck outlines latency measurements and rollout considerations."
        "\n\n"
        'https://datatracker.ietf.org/meeting/125/materials/slides-125-happy-hev3-in-firefox-00',
    ),
    (
        'Logic Theorist: the pioneering 1956 AI program',
        'Wikipedia revisits Logic Theorist, written by Newell, Simon, and Shaw to prove theorems from Principia Mathematica. It remains a milestone in symbolic reasoning and early computer science.'
        "\n\n"
        'https://en.wikipedia.org/wiki/Logic_Theorist',
    ),
    (
        'Science study examines LLM safety under pushback',
        'A paper published in Science tests whether large language models maintain safe medical guidance when users repeatedly push back. The results raise practical questions for clinical and consumer health deployments.'
        "\n\n"
        'https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F',
    ),
    (
        "George Orwell's essay: Reflections on Gandhi",
        "The Orwell Foundation hosts Orwell's 1949 essay weighing moral conviction against political realism. Even decades later, the writing stands out for its sharp, candid tone."
        "\n\n"
        'https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/reflections-on-gandhi/',
    ),
    (
        'Midnight in Hanoi: a dispatch on history and place',
        "Vince Coppola's Substack essay paints a vivid portrait of Hanoi through late-night observation and historical memory. It's a slower, atmospheric read compared to typical tech feeds."
        "\n\n"
        'https://vincecoppola.substack.com/p/midnight-in-hanoi',
    ),
    (
        'An explainer video making the rounds on HN',
        "This YouTube feature caught Hacker News readers' attention for its clear pacing and visual storytelling. Worth cueing up for a quick watch."
        "\n\n"
        'https://www.youtube.com/watch?v=DAMiS2PGTEE',
    ),
    (
        'What to do when a familiar tool gets backdoored',
        'Matthew Garrett reflects on supply-chain incident response after an anacron backdoor scare. The post emphasizes pragmatic detection, rebuilding trust, and reducing unnecessary privilege.'
        "\n\n"
        'https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/',
    ),
    (
        'Namios: a simpler, faster take on Nix',
        "Namios explores an alternative packaging and environment approach inspired by Nix's reproducibility goals with less cognitive overhead. It targets developers who like declarative builds without steep syntax."
        "\n\n"
        'https://namios.dev/#',
    ),
    (
        'Why challenging engineering projects are worth tackling',
        'Austin Henley collects practical advice on picking ambitious side projects that stretch your fundamentals. Building slightly beyond your comfort zone beats passive tutorial loops.'
        "\n\n"
        'https://austinhenley.com/blog/challengingprojects.html',
    ),
    (
        'Open 3D London in the browser',
        "Max Harrison's interactive project renders an open 3D view of London directly in a web browser. It highlights how far lightweight WebGL pipelines have come for civic geospatial data."
        "\n\n"
        'https://open-3d-london.maxharrison.me/',
    ),
    (
        "World's largest telescope dome completes first half-turn",
        'Nautilus highlights footage and engineering context from the giant telescope dome performing its first half-rotation. Moving thousands of tons smoothly to arcsecond precision is a remarkable mechanical feat.'
        "\n\n"
        'https://nautil.us/check-out-the-worlds-largest-telescope-dome-perform-its-first-ever-half-turn-1287912',
    ),
    (
        "Why glibc's cbrt function isn't strictly monotonic",
        "Nick Black documents a subtle floating-point quirk where glibc's cube-root function violates strict monotonicity on certain inputs. It's a classic reminder that numerical edge cases hide in foundational libraries."
        "\n\n"
        'https://nick-black.com/dankwiki/index.php/Glibc_cbrt_is_not_monotonic',
    ),
    (
        'IEEE Spectrum looks back at 150 years of the telephone',
        "IEEE Spectrum traces the telephone's 150-year evolution from analog copper circuits to packetized global networks. The retrospective shows how early switching innovations still echo in modern telecom."
        "\n\n"
        'https://spectrum.ieee.org/ieee-150-years-telephone',
    ),
    (
        'zllm: a lightweight LLM project on GitHub',
        "The zllm repository experiments with compact local inference and streamlined tooling. It's designed for developers who want to poke under the hood without massive framework layers."
        "\n\n"
        'https://github.com/MuhammadSadiyev/zllm',
    ),
    (
        'Over-engineering static site hosting for fun',
        "Overengineer.dev walks through a delightfully thorough architecture for hosting a simple static site. Even if you don't need every layer, the caching and DNS trade-offs are instructive."
        "\n\n"
        'https://overengineer.dev/blog/2026/12/26/static-site-hosting/',
    ),
    (
        'Building a tiny e-ink keychain display',
        'Abhi documents the process of putting together a pocket-sized e-ink keychain gadget. The build log covers low-power sleep budgets, enclosure choices, and crisp monochrome graphics.'
        "\n\n"
        'https://abhi.now/blog/an-eink-keychain-thing/',
    ),
    (
        'Another technical talk shared on YouTube',
        'A YouTube presentation that sparked discussion on Hacker News this week, blending clear demonstrations with practical engineering takeaways.'
        "\n\n"
        'https://www.youtube.com/watch?v=rytQgMhjh5I',
    ),
    (
        'EZTV hacked to serve Windows malware',
        'TorrentFreak reports that the popular torrent site EZTV suffered a compromise that swapped legitimate downloads for Windows malware. The incident underscores how quickly untrusted mirrors can turn hostile.'
        "\n\n"
        'https://torrentfreak.com/popular-torrent-site-eztv-hacked-tv-shows-replaced-with-windows-malware/',
    ),
    (
        'Toyota targets 2027–2028 for solid-state EV batteries',
        "Electrek covers Toyota's updated timeline pointing to 2027–2028 for commercial all-solid-state EV battery rollouts. Industry watchers remain focused on manufacturing yield and pack-level costs."
        "\n\n"
        'https://electrek.co/2026/12/22/toyota-says-all-solid-state-ev-batteries-coming-2027-2028/',
    ),
    (
        'Touch screens for Home Assistant with ESPHome and LVGL',
        "Max Gramser's open-source repository shares configs and UI layouts for driving wall-mounted ESPHome touchscreens with LVGL. It's a clean blueprint for snappy local smart-home dashboards."
        "\n\n"
        'https://github.com/MaxGramser/homeassistant_espscreen',
    ),
    (
        'Hourglass: a minimalist web showcase',
        "Enterhourglass.com offers a calm, visual web experience built around time and pacing. It's a brief creative detour worth clicking through."
        "\n\n"
        'https://enterhourglass.com/',
    ),
    (
        'Global Times tech and policy update',
        'Global Times published a late-December dispatch covering international trade and technology developments. Readers are comparing its framing against Western policy coverage.'
        "\n\n"
        'https://www.globaltimes.cn/page/202612/1376957.shtml',
    ),
    (
        "Remembering Clint Eastwood's long career",
        "Ars Technica shares a retrospective look at Clint Eastwood's decades in front of and behind the camera. The piece highlights his unmistakable pacing and enduring influence on American cinema."
        "\n\n"
        'https://arstechnica.com/culture/2026/12/in-memoriam-clint-eastwood/',
    ),
    (
        'Superintelligence-1: an experimental repo on GitHub',
        "CyberTofue's Superintelligence-1 repository shares code and experiments exploring autonomous agent workflows. It's one of several indie sandboxes popping up around tool-using models."
        "\n\n"
        'https://github.com/CyberTofue/Superintelligence-1',
    ),
    (
        'Gosrasstrel: historical context on Wikipedia',
        'Wikipedia documents the history and terminology behind Gosrasstrel, an entry linked from a broader historical discussion on Hacker News.'
        "\n\n"
        'https://en.wikipedia.org/wiki/Gosrasstrel',
    ),
    (
        'Migrating a chart library from SVG back to Canvas',
        'Groundcover shares the engineering rationale behind moving its observability charts from SVG back to Canvas. High-density dashboards pushed DOM rendering overhead past comfortable frame budgets.'
        "\n\n"
        'https://www.groundcover.com/blog/migrating-our-chart-library-from-svg-to-canvas-again',
    ),
    (
        'Ladybird browser releases 2026.52.0',
        'The independent Ladybird browser shipped its 2026.52.0 milestone release, continuing steady progress on web standards compatibility and rendering stability.'
        "\n\n"
        'https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.52.0',
    ),
    (
        'Video report on tensions east of Taiwan',
        'CNN shares video coverage examining maritime maneuvering and control efforts in waters east of Taiwan. Analysts note the strategic importance of nearby shipping lanes.'
        "\n\n"
        'https://www.cnn.com/2026/12/27/world/video/china-attempts-to-control-in-waters-east-of-taiwan-digvid',
    ),
    (
        'Astronauts conduct year-end ISS coolant pump spacewalk',
        'Space.com covers NASA astronauts working outside the International Space Station to remove and replace a failed coolant pump module. Follow-up work is scheduled to reconnect fluid lines and restore full redundancy.'
        "\n\n"
        'https://www.space.com/space-exploration/international-space-station/watch-2-astronauts-take-a-year-end-spacewalk-to-repair-vital-iss-cooling-system-today',
    ),
    (
        'D-Modem: experimenting with modern data modems',
        'The D-Modem GitHub organization hosts experiments around resilient digital modulation and data transmission. It appeals to tinkerers interested in software-defined radio and retro protocols.'
        "\n\n"
        'https://github.com/D-Modem',
    ),
    (
        'askgit: query your Git history with SQL',
        "Askgit lets developers inspect commits, branches, and repository metadata using familiar SQL queries. It's a handy utility for release audits and engineering analytics."
        "\n\n"
        'https://github.com/patrickdevivo/askgit',
    ),
    (
        'John Baez on a post-Millennium math problem',
        'John Carlos Baez reflects on what comes next for mathematics after AI-assisted tools begin tackling landmark conjectures. His post mixes technical clarity with thoughtful perspective on understanding vs. proof.'
        "\n\n"
        'https://johncarlosbaez.wordpress.com/2026/12/25/post-millennium-problem-1/',
    ),
    (
        'Icon Cooking interactive demo',
        "Icon.cooking's demo showcases a crisp approach to building and customizing interface icons. It's a handy bookmark for designers and front-end engineers."
        "\n\n"
        'https://icon.cooking/demo',
    ),
    (
        'Chess in the Park: a lightweight browser game',
        'Chess in the Park offers a relaxed, browser-based chess sandbox with clean visuals. A quick pick if you enjoy casual games between tasks.'
        "\n\n"
        'https://chess-in-the-park.crisp-rain-5916.chatgpt.site/',
    ),
    (
        'A level-headed AI explainer for worried friends',
        'The Register published a grounded guide meant to share with non-technical friends feeling anxious about AI headlines. It separates real risks from sci-fi hype in plain language.'
        "\n\n"
        'https://www.theregister.com/ai-and-ml/2026/12/22/if-someone-you-love-is-freaking-out-about-ai-have-them-read-this-article/5318208',
    ),
    (
        "A near-death experience and life's pivot points",
        "CNN profiles Sarah Taylor's account of surviving a critical medical emergency and how it reshaped her priorities afterward. It's a reflective human-interest read."
        "\n\n"
        'https://www.cnn.com/2026/12/09/world/sarah-taylor-near-death-experience-pivot-points',
    ),
    (
        'Inference.coop documentation overview',
        'Inference.coop publishes documentation for cooperative compute and model hosting. The guide covers onboarding, API usage, and shared governance principles.'
        "\n\n"
        'https://docs.inference.coop/',
    ),
    (
        'Preserving the blocky charm of British Teletext',
        "Teletext.mb21.co.uk maintains a rich archive celebrating classic broadcast Teletext pages, typography, and pixel art. It's a nostalgic reminder of how much information fit into kilobytes."
        "\n\n"
        'https://teletext.mb21.co.uk/',
    ),
    (
        'Dutch court halts Meta smart glasses sales',
        'Reuters reports that a Dutch court ordered Meta to pause sales of its smart glasses in the Netherlands over privacy concerns. Regulators across Europe are scrutinizing discreet wearable cameras more closely.'
        "\n\n"
        'https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/',
    ),
    (
        'Trump declines to sign AI chip export bills',
        'The New York Times covers the White House decision not to sign pending AI chip export legislation. The move sparked renewed debate across Congress over trade leverage and national security.'
        "\n\n"
        'https://www.nytimes.com/2026/12/27/us/politics/trump-says-he-will-not-sign-ai-chip-bills.html',
    ),
    (
        'OSS-Security mailing list advisory',
        'A December 24 posting on oss-security details a vulnerability disclosure and patch coordination notes for maintainers. Open-source administrators rely on the list for early technical context.'
        "\n\n"
        'https://www.openwall.com/lists/oss-security/2026/12/24/12',
    ),
    (
        '2026 in environment and climate',
        "PBS NewsHour republished Knowable Magazine's year-end climate roundup, weighing missed emissions targets and a strong El Niño against solar, battery storage, and conservation gains."
        "\n\n"
        'https://www.pbs.org/newshour/science/2026-in-environment-and-climate',
    ),
    (
        'NIST updates its stance on post-quantum timelines',
        'NIST published a statement assessing recent cryptographic research and signaling a faster transition timeline toward post-quantum encryption standards.'
        "\n\n"
        'https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security',
    ),
    (
        'Digital monasticism and unplugging intentionally',
        "The Long Now Foundation explores the idea of 'digital monasticism'—borrowing structured quiet and deliberate boundaries to regain focus in an always-connected era."
        "\n\n"
        'https://longnow.org/ideas/digital-monasticism-benedict-john-last/',
    ),
    (
        'User finds backdoor disguised as a Nix update service',
        'A NixOS Discourse thread documents a user uncovering a malicious service masquerading as a system updater. Community members quickly dissected the persistence mechanism and cleanup steps.'
        "\n\n"
        'https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793',
    ),
    (
        'The Grug Brained Developer remains timeless',
        "Grugbrain.dev's tongue-in-cheek manifesto on resisting unnecessary complexity keeps resurfacing for a reason. Favoring boring, understandable systems rarely goes out of style."
        "\n\n"
        'https://grugbrain.dev/',
    ),
    (
        'Python 3.15.3 maintenance release is out',
        'Python.org released version 3.15.3 with over 400 bugfixes and build improvements across the 3.15 line. The release page summarizes fixes alongside headline 3.15 features like the Tachyon profiler.'
        "\n\n"
        'https://www.python.org/downloads/release/python-3153/',
    ),
    (
        "A planet up to twice Earth's mass beyond Neptune?",
        "ScienceDaily summarizes a Royal Astronomical Society finding suggesting a distant hidden world up to twice Earth's mass could orbit far beyond Neptune."
        "\n\n"
        'https://www.sciencedaily.com/releases/2026/12/261214013817.htm',
    ),
    (
        'How Google built a data-center supply chain AI platform',
        "Google's Developers Blog describes using ADK and MCP to coordinate data-center supply chain workflows. The post dives into tool orchestration, data grounding, and operational guardrails."
        "\n\n"
        'https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/',
    ),
    (
        'Maxell sees a 47% boom in CD and DVD sales',
        "Tom's Hardware reports a surprising jump in blank optical media demand for Maxell. Nostalgia, archival backups, and physical media collectors are all helping keep discs alive."
        "\n\n"
        'https://www.tomshardware.com/pc-components/storage/media-maker-maxell-cheers-47-percent-boom-in-cd-and-dvd-sales-iconic-blank-media-maker-is-also-on-the-lookout-for-good-news-about-cassettes-blu-rays-and-flash-drives',
    ),
    (
        'Embrace the suck: notes on persistence',
        'Fatih Arslan shares a short year-end reflection on pushing through awkward, frustrating phases in engineering and life. Momentum often comes from showing up before things feel clean.'
        "\n\n"
        'https://arslan.io/2026/12/25/embrace-the-suck/',
    ),
    (
        'Testing GitHub workflows over IPv6',
        'Bitblueten.de documents quirks and workarounds encountered when interacting with GitHub over IPv6-only networks. Handy notes for anyone trimming IPv4 dependencies.'
        "\n\n"
        'https://bitblueten.de/posts/2026-01-24-github-ipv6/',
    ),
    (
        'Live streaming hub for 40C3 talks',
        "The CCC media team's live streaming portal provides real-time access to talks from the 40th Chaos Communication Congress. Recordings are archived as sessions wrap up."
        "\n\n"
        'https://streaming.media.ccc.de/40c3',
    ),
    (
        'A guide to ergodic literature',
        "Beautiful Books introduces ergodic literature—works where readers navigate footnotes, branching pages, or non-linear structures. It's a fun tour of playful book design."
        "\n\n"
        'https://beautifulbooks.info/ergodic-literature-guide/',
    ),
    (
        'Bookworm: a compact tool repository on GitHub',
        "Resarytrew's Bookworm repository offers an open-source codebase geared toward lightweight reading and text handling. Worth a peek if you tinker with personal libraries."
        "\n\n"
        'https://github.com/resarytrew/bookworm',
    ),
    (
        'AI and ML discussion highlight on Comentr',
        'Comentr aggregates commentary on a recent AI engineering development, pulling together viewpoints from builders weighing performance against reliability.'
        "\n\n"
        'https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27',
    ),
    (
        'Mistral introduces Mistral Discovery',
        'Mistral AI published an announcement introducing Mistral Discovery, highlighting new capabilities aimed at research and exploration workflows.'
        "\n\n"
        'https://mistral.ai/news/mistral-discovery/',
    ),
    (
        'Thinking Machines shares Inkling Interaction notes',
        'Thinking Machines Lab posted an update on Inkling Interaction, exploring more natural ways for people and models to collaborate on iterative tasks.'
        "\n\n"
        'https://thinkingmachines.ai/news/inkling-interaction/',
    ),
    (
        'RogueLM: a roguelike experiment powered by LLMs',
        "Italianconcerto's RogueLM pairs classic roguelike mechanics with language-model generation on GitHub. It's a playful testbed for keeping generative text grounded inside game rules."
        "\n\n"
        'https://github.com/italianconcerto/roguelm',
    ),
    (
        'NPR reports on dementia care gaps in Montana',
        'NPR examines the strain facing families and rural hospitals dealing with acute dementia-related psychiatric crises. The piece highlights shortages of specialized long-term beds.'
        "\n\n"
        'https://www.npr.org/2026/12/27/nx-s1-6035816/dementia-psychiatric-crisis-suicide-alzheimers-aging-montana',
    ),
    (
        'C-Portify: porting helpers on GitHub',
        'C-Portify is an open-source project focused on assisting with C code portability and migration tasks. It reflects renewed attention to keeping legacy systems maintainable.'
        "\n\n"
        'https://github.com/1c3d1v3r/C-Portify',
    ),
    (
        'An in-browser STM32 bare-metal IDE',
        'An EEVblog forum thread showcases a browser-based IDE for bare-metal STM32 microcontroller projects. Eliminating local toolchain setup lowers the barrier to quick hardware tests.'
        "\n\n"
        'https://www.eevblog.com/forum/microcontrollers/in-browser-stm32-bare-metal-ide/',
    ),
    (
        'Engineering notes on solving tricky systems bugs',
        'Cole Labs kicked off a multi-part technical series walking step by step through diagnosing and resolving a stubborn engineering problem.'
        "\n\n"
        'https://blog.colelabs.dev/posts/irs-solving-part1/',
    ),
    (
        'A proposal for a new KDE styling system',
        "The Libre News covers a proposal aimed at modernizing KDE's styling architecture. The plan focuses on consistency across desktop apps while keeping customization accessible."
        "\n\n"
        'https://thelibre.news/a-proposal-for-a-new-kde-styling-system/',
    ),
    (
        'NYC Overworld: mapping the city creatively',
        "NYC Overworld reimagines New York City's streets and landmarks in a playful interactive web map. It's a fun showcase of stylized urban cartography."
        "\n\n"
        'https://nycoverworld.volkopat.me/',
    ),
    (
        "New York Times reports on Ukraine's ballistic missiles",
        "The New York Times examines Ukraine's domestic missile development efforts and how long-range capabilities are shifting operational planning."
        "\n\n"
        'https://www.nytimes.com/2026/12/27/world/europe/ukraine-ballistic-missiles.html',
    ),
    (
        'Building a Ruby compiler, part two',
        'Tim Morgan continues documenting the journey of writing a Ruby compiler from scratch. Part two dives into intermediate representations, edge-case semantics, and code generation.'
        "\n\n"
        'https://mpov.timmorgan.org/i-built-a-ruby-compiler-part-2/',
    ),
    (
        'A strange form of one-dimensional magnetism discovered',
        'ScienceDaily covers physicists observing a spin-Peierls-like nonmagnetic ground state below 34 kelvin in a one-dimensional quantum spin system. The finding sheds light on exotic low-temperature matter.'
        "\n\n"
        'https://www.sciencedaily.com/releases/2026/12/261223070414.htm',
    ),
    (
        'Fermion Research publishes Neutrino 2 findings',
        'Fermion Research shared technical notes on Neutrino 2, outlining its latest experimental results and model evaluations.'
        "\n\n"
        'https://www.fermionresearch.com/research/neutrino-2/',
    ),
    (
        'Rejigged: a focused indie web utility',
        'Rejigged.app presents a streamlined web tool built for quick rearranging and workflow tweaks. It favors minimal friction over bloated feature lists.'
        "\n\n"
        'https://rejigged.app/',
    ),
    (
        'Running a Hackintosh on Thelio Astra with an AMD GPU',
        "Jeff Geerling documents getting macOS running on System76's Thelio Astra hardware paired with an AMD graphics card. As always, the write-up covers every quirk and BIOS tweak along the way."
        "\n\n"
        'https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/',
    ),
    (
        'Tencent releases Hy4.1-flash on GitHub',
        "Tencent's Hunyuan team published Hy4.1-flash, emphasizing fast inference and compact deployment options for developers testing open-weight models."
        "\n\n"
        'https://github.com/Tencent-Hunyuan/Hy4.1-flash',
    ),
    (
        'Boris Cherny reflects on the software singularity',
        'Boris Cherny writes about how rapid gains in automated coding are changing the day-to-day craft of software engineering. He focuses on verification, taste, and system architecture.'
        "\n\n"
        'https://borischerny.com/ai/2026/12/21/software-singularity.html',
    ),
    (
        'Scheme Index: a tidy R7RS reference',
        "Aartaka's Scheme Index collects R7RS procedures into one clean, searchable reference page. Handy for anyone exploring minimalist Lisp dialects."
        "\n\n"
        'https://scheme-index.aartaka.me/r7rs_all.html',
    ),
    (
        'Thin NbP wires outperform copper in computer chips',
        "ASM International highlights research showing ultra-thin niobium phosphide interconnects beating copper's conductivity at nanometer scales. Better interconnects could reduce heat and resistance in future nodes."
        "\n\n"
        'https://www.asminternational.org/thin-nbp-wires-outperform-copper-in-computer-chips/',
    ),
    (
        'WholeChip: open tooling for chip exploration',
        "RavenscarAI's WholeChip repository shares code geared toward chip-level analysis and simulation. Open hardware tooling continues to attract smaller research teams."
        "\n\n"
        'https://github.com/RavenscarAI/WholeChip',
    ),
    (
        'There Are No Gardens on the Internet',
        "Hyundai Artlab features Chia Amisola's digital commission reflecting on digital spaces, maintenance, and the illusion of effortless permanence online."
        "\n\n"
        'https://artlab.hyundai.com/commissions/chia-amisola-there-are-no-gardens-on-the-internet',
    ),
    (
        'Christmas Eve spacewalk keeps the ISS cooling loop running',
        'The Washington Post covers astronauts stepping outside the International Space Station on Christmas Eve for crucial exterior repairs. Coordination between ground teams and orbit stayed tight throughout the EVA.'
        "\n\n"
        'https://www.washingtonpost.com/world/2026/12/24/astronauts-conduct-christmas-eve-spacewalk-repair-iss/',
    ),
    (
        "KFC Japan's latest seasonal press release",
        'A quirky KFC Japan release popped up on Hacker News, offering a peek at seasonal marketing traditions around the holidays in Japan.'
        "\n\n"
        'https://japan.kfc.co.jp/news_release/8208',
    ),
    (
        'Meet EvenLab: a collaborative web project',
        "EvenLab's web app explores lightweight interactive collaboration directly in the browser. Worth a quick look if you follow indie product prototypes."
        "\n\n"
        'https://meetevenlab.vercel.app/',
    ),
    (
        'Along the River Run: an essay in The American Scholar',
        "The American Scholar shares a reflective essay following geography, memory, and quiet persistence along a river corridor. It's a crisp long-form read."
        "\n\n"
        'https://theamericanscholar.org/along-the-river-run/',
    ),
    (
        "Video pick from this week's Hacker News feed",
        'A widely upvoted YouTube video covering an inventive engineering build and clear step-by-step explanation.'
        "\n\n"
        'https://www.youtube.com/watch?v=ILOnf8ZRgcY',
    ),
    (
        'Matrix explores metadata-private messaging',
        'The Matrix blog outlines research and protocol work aimed at reducing metadata leakage in federated chat. Protecting who talks to whom remains a harder problem than encrypting message content.'
        "\n\n"
        'https://matrix.org/blog/2026/12/24/metadata-private-matrix/',
    ),
    (
        'Why cutting files is a broken abstraction',
        "Hugo Barrera argues that traditional clipboard 'cut' semantics for files introduce needless ambiguity and failure modes across filesystems. Explicit move workflows are easier to reason about."
        "\n\n"
        'https://whynothugo.nl/journal/2026/10/04/cutting-files-is-a-broken-abstraction/',
    ),
    (
        'Calif.io publishes AirDrop security research',
        'Security researchers at Calif.io shared findings from inspecting AirDrop internals and wireless discovery protocols. The post highlights subtle edge cases in proximity-based sharing.'
        "\n\n"
        'https://calif.io/research/airdrop',
    ),
    (
        'The Moon may preserve 100 million years of supernovas',
        'ScienceDaily covers a University of Hawaii study showing lunar soil could retain a long-term record of ancient stellar explosions, tested against Apollo samples.'
        "\n\n"
        'https://www.sciencedaily.com/releases/2026/12/261213035446.htm',
    ),
    (
        'SpaceX Starship Flight 16 live recap',
        "Space.com tracked SpaceX's Starship Flight 16 mission on December 22, including its ambitious booster and ship landing attempts. The timeline captures key milestones from liftoff to recovery."
        "\n\n"
        'https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt',
    ),
    (
        'Regolith Desktop: i3 meets GNOME ergonomics',
        "Regolith Desktop pairs the speed of a tiling window manager with GNOME's familiar settings and session management. It's a popular middle ground for Linux users who want keyboard-driven workflows without starting from scratch."
        "\n\n"
        'https://regolith-desktop.com/',
    ),
    (
        'AI-assisted proof tackles a 165-year-old math mystery',
        'ScienceDaily summarizes a proposed 17-million-line AI-assisted proof targeting the generalized Riemann hypothesis. Experts say verification looks promising even as human intuition lags behind.'
        "\n\n"
        'https://www.sciencedaily.com/releases/2026/12/261220235615.htm',
    ),
    (
        'What makes a quantum programming language?',
        'Abhamra explores the core abstractions—superposition, entanglement, and measurement—that distinguish quantum programming languages from classical ones. The post compares how leading SDKs model circuits.'
        "\n\n"
        'https://abhamra.com/blog/what-makes-a-quantum-pl/',
    ),
    (
        'Pizzint.watch: playful OSINT humor',
        'Pizzint.watch turns the classic late-night pizza-order meme into a lighthearted monitoring dashboard. A fun reminder not to take every open-source metric too seriously.'
        "\n\n"
        'https://www.pizzint.watch/',
    ),
    (
        'Armin Ronacher: endings and beginnings',
        'Armin Ronacher shares a thoughtful year-end essay looking back at shifting software norms in 2026 and what keeps building software rewarding heading into the next year.'
        "\n\n"
        'https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/',
    ),
    (
        'Coinbase confirms corporate funds theft',
        'Crypto.news reports that Coinbase confirmed a theft affecting corporate funds. The coverage outlines what the company disclosed about containment and customer-asset separation.'
        "\n\n"
        'https://crypto.news/coinbase-confirms-corporate-funds-theft/',
    ),
    (
        'Rapid diagnostic tech identifies four diseases in an hour',
        "Notre Dame's ConductorShare highlights new diagnostic technology capable of identifying four deadly diseases within about an hour. Faster turnaround could help clinicians start targeted care much sooner."
        "\n\n"
        'https://conductorshare.nd.edu/news/new-technology-can-diagnose-four-deadly-diseases-in-an-hour/',
    ),
    (
        "France's ANTAI fine-payment system suspended",
        "Hol.org notes the temporary suspension of France's automated traffic-fine payment portal, ANTAI. Online civic infrastructure outages quickly ripple into everyday deadlines."
        "\n\n"
        'https://hol.org/blog/france-antai-amendes-fine-payment-suspended',
    ),
    (
        'Firecracker vs. gVisor for AI agent sandboxes',
        'E2B compares Firecracker microVMs against gVisor containers for isolating untrusted code executed by AI agents. The guide weighs cold-start latency, kernel attack surface, and memory overhead.'
        "\n\n"
        'https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes',
    ),
    (
        'How Paris reshaped its streets around 15-minute living',
        'El País traces how Paris drastically reduced car dominance through bike lanes, pedestrian plazas, and neighborhood planning. Supporters and critics alike examine how the city feels day to day.'
        "\n\n"
        'https://english.elpais.com/lifestyle/2026-12-27/the-15-minute-miracle-or-how-paris-dethroned-the-car.html',
    ),
    (
        'A programmable Christmas tree project',
        "Progklub.si documents a festive build turning a Christmas tree into a programmable LED canvas. It's a fun mix of microcontrollers, animation scripts, and seasonal flair."
        "\n\n"
        'https://progklub.si/news/programmable-christmas-tree/',
    ),
    (
        'Highlights of Ruby 4.1',
        'Nithin Bekal summarizes the notable language features, standard-library updates, and performance improvements arriving in Ruby 4.1. A crisp read if you maintain Ruby apps.'
        "\n\n"
        'https://nithinbekal.com/posts/ruby-4-1/',
    ),
    (
        'Fifteen fascinating historical finds revealed in 2026',
        "Smithsonian Magazine rounds up 15 standout archaeological and historical discoveries from 2026—from a Viking coin hoard in Norway to a lost Georgia O'Keeffe painting found in a closet."
        "\n\n"
        'https://www.smithsonianmag.com/history/fifteen-fascinating-finds-revealed-in-2026-from-an-unopened-wardrobe-in-pompeii-to-a-lost-georgia-okeeffe-masterpiece-180990053/',
    ),
    (
        'Labstock: minimalist hardware and lab gear',
        'Labstock.shop curates stripped-down electronics and workshop essentials. A neat stop if you enjoy well-chosen tools and tidy bench setups.'
        "\n\n"
        'https://www.labstock.shop/',
    ),
)

_DECK = []


def generate_content():
    """Return a (subject, body) pair, cycling through a shuffled deck to avoid repeats within a run."""
    if not _DECK:
        _DECK.extend(MESSAGES)
        random.shuffle(_DECK)
    subject, body = _DECK.pop()
    return subject, body + "\n"
