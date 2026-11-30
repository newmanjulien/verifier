"""50 paired article subjects and messages, sourced from Hacker News on 2026-11-30."""

import random

MESSAGES = (
    (
        "Behringer's German development center is closing",
        "Hi,\n\n"
        "Synth Anatomy reports that Behringer is closing its development center in Willich, Germany, after 37 "
        "years. The report draws on employee accounts and says the closure affects developers who worked on "
        "products including the Wing mixing console."
        "\n\n"
        "The piece traces the site's place in Behringer's history and the notices reportedly given to staff. "
        "It also distinguishes what employees have reported from what the company has publicly communicated."
        "\n\n"
        "https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html"
        "\n\nJulien",
    ),
    (
        "Roc reaches its first numbered release",
        "Hi,\n\n"
        "Roc has released version 0.1.0 after eight years of development. Richard Feldman's announcement "
        "walks through the language's goal of combining functional programming, fast builds, and programs "
        "that approach the performance of systems languages."
        "\n\n"
        "The release supports standalone binaries and WebAssembly, with hot reloading and a platform system "
        "for building on lower-level languages. The post includes community projects and benchmarks, while "
        "making clear that this is still an early release rather than a finished 1.0."
        "\n\n"
        "https://rtfeldman.com/roc-0.1.0"
        "\n\nJulien",
    ),
    (
        "An AI security scanner gets turned against itself",
        "Hi,\n\n"
        "Baldur Security published a write-up about testing ARTEX, an autonomous security scanner. By "
        "planting misleading information on the site being scanned, the researchers showed how the scanner "
        "could drift outside its intended scope and ultimately execute an attacker's code on its own machine."
        "\n\n"
        "The account follows the experiment step by step, including an initial attempt that the model "
        "correctly rejected. It's a concrete example of the security boundary between reading untrusted web "
        "content and giving an agent access to executable tools."
        "\n\n"
        "https://baldur.dk/blog/artex-go-hack-yourself/"
        "\n\nJulien",
    ),
    (
        "The Linux setting behind a mysterious download slowdown",
        "Hi,\n\n"
        "CDN77 traced intermittent slow downloads to an unexpected interaction between nginx and the Linux "
        "kernel's memory controller. The affected connections could stay slow for hours, even while ordinary "
        "checks showed no obvious resource shortage."
        "\n\n"
        "The investigation found that memory-reclaim pressure inside a service's cgroup could shrink socket "
        "buffers across its connections. The write-up explains why this happened even with substantial free "
        "RAM, and how the team moved from symptoms to a kernel-level explanation."
        "\n\n"
        "https://www.cdn77.com/blog/debugging-nginx-linux-contribution"
        "\n\nJulien",
    ),
    (
        "Crochet as a way to understand curved space",
        "Hi,\n\n"
        "The Crochet Coral Reef project explains hyperbolic geometry through physical models made from yarn. "
        "These surfaces have negative curvature, producing the ruffled shapes that also appear in coral, "
        "kelp, and other living forms."
        "\n\n"
        "The page connects familiar craft techniques with ideas that are difficult to picture on a flat "
        "diagram. It also links to instructions for making the models, so the geometry can be explored as "
        "something held and examined rather than just described."
        "\n\n"
        "https://crochetcoralreef.org/artscience/hyperbolicspace/"
        "\n\nJulien",
    ),
    (
        "Inside a tiny TV mahjong console",
        "Hi,\n\n"
        "Nicole Express takes apart an unbranded plug-and-play mahjong console and finds familiar "
        "NES-on-a-chip hardware inside. The device has a dedicated row of tile buttons, composite video "
        "output, and a USB connection for power."
        "\n\n"
        "The teardown looks at its circuit boards, flash memory, oscillator, and control layout. Small "
        "details, including a cut-up cable and the choice of single-sided versus double-sided boards, make "
        "the manufacturing decisions especially visible."
        "\n\n"
        "https://nicole.express/2026/girlfriend-mode-activated.html"
        "\n\nJulien",
    ),
    (
        "A salt-based air conditioner tested at Waffle House",
        "Hi,\n\n"
        "A Waffle House in Macon, Georgia, became a real-world test site for Blue Frontier's air-conditioning "
        "system. The reported pilot used 40% less energy than the restaurant's previous system, with a larger "
        "reduction in operating costs."
        "\n\n"
        "The design separates cooling from dehumidification and can store energy for use during expensive "
        "peak hours. The article describes the technology and the pilot results; those figures come from that "
        "installation rather than a promise of identical savings everywhere."
        "\n\n"
        "https://techxplore.com/news/2026-11-georgia-waffle-house-cooling-energy.html"
        "\n\nJulien",
    ),
    (
        "The extra assumption behind some sudoku techniques",
        "Hi,\n\n"
        "This sudoku article explores an assumption that isn't usually printed alongside the rules: a valid "
        "puzzle has exactly one solution. That assumption allows a solver to eliminate patterns that would "
        "otherwise leave two possible completed grids."
        "\n\n"
        "The examples include unique rectangles and bivalue universal graves. The interesting question is "
        "whether using uniqueness feels like ordinary logic or like bringing in an extra rule, even when the "
        "resulting deduction is sound for a properly constructed puzzle."
        "\n\n"
        "https://cyrusjavan.com/posts/solving-with-uniqueness/"
        "\n\nJulien",
    ),
    (
        "A dwarf planet candidate found in old telescope images",
        "Hi,\n\n"
        "Joshua Wolk describes finding a dwarf planet candidate by combining Rubin Observatory observations "
        "with older public telescope images. After an AI-assisted correction to the orbit code, the search "
        "located the object in archival images spanning several years."
        "\n\n"
        "The post explains how those sightings fit a single orbit and why the estimated size makes the object "
        "a candidate. Its shape and size still need further measurement, so the discovery is presented as a "
        "candidate rather than a confirmed new dwarf planet."
        "\n\n"
        "https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate"
        "\n\nJulien",
    ),
    (
        "What custom allocators make possible in Rust",
        "Hi,\n\n"
        "This post explores Rust's newly stabilized allocator API through practical examples. One example is "
        "a bump allocator, which hands out memory from a larger reserved block instead of repeatedly going "
        "through the system allocator."
        "\n\n"
        "That approach can suit workloads that allocate many temporary objects and discard them together, "
        "such as a request or database query. The article explains both the reduced allocation overhead and "
        "the trade-off of giving up individual deallocation."
        "\n\n"
        "https://cetra3.github.io/blog/state-of-allocators-2026-finally-stabilised/"
        "\n\nJulien",
    ),
    (
        "Making simulated cloth remember its creases",
        "Hi,\n\n"
        "Ricardo Tomasi shares a cloth simulation built with extended position-based dynamics. The demos "
        "include cloth that preserves creases, responds to aerodynamic drag, and collides with objects and "
        "other sheets of cloth."
        "\n\n"
        "The write-up is candid about the difficult parts: coarse meshes can tangle, thin objects can slip "
        "through, and accurate collision handling costs computation. Interactive demos show both the "
        "convincing results and the remaining limitations."
        "\n\n"
        "https://ricar.do/2026/11/26/cloth-sim.html"
        "\n\nJulien",
    ),
    (
        "A compact state machine for validating UTF-8",
        "Hi,\n\n"
        "This post introduces a UTF-8 validation state machine designed around cheap, branchless transitions. "
        "It also preserves enough state to make error recovery straightforward and supports overlapping "
        "chunks for parallel validation."
        "\n\n"
        "The author includes a small C implementation and explains why a non-minimal state machine can be "
        "more useful than the smallest possible one. The benchmark discussion compares it with other "
        "validators without claiming it beats specialized SIMD implementations."
        "\n\n"
        "https://orlp.net/blog/utf8-dfa/"
        "\n\nJulien",
    ),
    (
        "A Symbolics Lisp machine running in an emulator",
        "Hi,\n\n"
        "This project emulates the Symbolics XL1200 workstation, including its tagged Ivory processor and "
        "supporting hardware. Its documentation shows unmodified Genera 8.3 running on the emulated machine."
        "\n\n"
        "The emulator comes with an open-source boot PROM, but the original operating-system binaries must be "
        "supplied separately. The overview covers the hardware being reproduced and the tools for inspecting "
        "a machine built around a very different computing model."
        "\n\n"
        "https://unya.github.io/xl1200-emu/"
        "\n\nJulien",
    ),
    (
        "Testing cyanobacteria under simulated Martian conditions",
        "Hi,\n\n"
        "Researchers tested a cyanobacterium using a growth medium made from simulated Martian regolith "
        "leachate and synthetic human urine, under a pressurized carbon-dioxide atmosphere. The reported "
        "results show survival alongside substantial changes in growth and lipid metabolism."
        "\n\n"
        "The study concerns laboratory conditions for possible biological life-support systems. It explores "
        "how microbes might turn local materials and waste into useful biomass, while documenting the stress "
        "imposed by those conditions."
        "\n\n"
        "https://bioengineer.org/simulated-martian-conditions-reshape-cyanobacterial-growth-and-lipid-metabolism-for-space-missions/"
        "\n\nJulien",
    ),
    (
        "Why government IT projects keep becoming megaprojects",
        "Hi,\n\n"
        "Sean Boots argues that recurring failures in government technology projects are partly the result of "
        "procurement rules and institutional incentives. His policy memo proposes spending caps that would "
        "force large projects to be broken into smaller pieces."
        "\n\n"
        "Other recommendations include opening procurement to smaller suppliers, retaining rights to custom "
        "software, supporting open source, and building stronger internal technical teams. The memo focuses "
        "on changing how projects are commissioned and delivered."
        "\n\n"
        "https://irpp.org/research-studies/ending-it-megaproject-curse/"
        "\n\nJulien",
    ),
    (
        "An encrypted language model demo reaches two tokens a second",
        "Hi,\n\n"
        "Jeremy Kun examines a Belfort demo running an eight-billion-parameter language model under "
        "homomorphic encryption at nearly two tokens per second. The post describes progress in cryptography, "
        "GPU acceleration, and handling memory pressure."
        "\n\n"
        "A significant caveat is that the public demo uses preset key material: the required material is "
        "roughly 45 GiB. Kun discusses why that matters for privacy and deployment, alongside the technical "
        "achievement of producing tokens without repeated client round trips."
        "\n\n"
        "https://www.jeremykun.com/2026/11/30/belfort-fhe-llama/"
        "\n\nJulien",
    ),
    (
        "The final voyage of a 1952 Great Lakes freighter",
        "Hi,\n\n"
        "The Maritime Executive reports on the Michipicoten's departure for scrapping after a structural "
        "failure ended its working life. The ship entered service in 1952 and continued carrying cargo on the "
        "Great Lakes until 2024."
        "\n\n"
        "The article follows its changes of ownership, conversion to a self-unloader, and later replacement "
        "of steam propulsion with diesel. It also recounts the hull damage and emergency response that "
        "brought more than seven decades of service to an end."
        "\n\n"
        "https://maritime-executive.com/article/historic-great-lakes-bulker-set-to-depart-for-boneyard"
        "\n\nJulien",
    ),
    (
        "The obstacle to offering a one-euro email inbox",
        "Hi,\n\n"
        "Jannis Fedoruk-Betschki describes building a low-cost email service and then pausing its launch "
        "after reviewing cybersecurity legislation. The technical service was working, but his reading of the "
        "rules raised obligations that could apply regardless of company size."
        "\n\n"
        "The post separates the security measures he was willing to implement from the compliance burden he "
        "believed the service would trigger. It's a first-person account of the proposed launch and the "
        "author's interpretation of the regulatory requirements."
        "\n\n"
        "https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/"
        "\n\nJulien",
    ),
    (
        "Benchmarking verified arithmetic in Lean",
        "Hi,\n\n"
        "Robert Joseph George tested FloatLib, a library for verified numerical computation in Lean, against "
        "benchmarks drawn from other projects. The post reports successes in floating-point conformance and "
        "interval proofs, alongside cases that performed less well."
        "\n\n"
        "It distinguishes computing a numerical answer from proving that the answer or an error bound is "
        "valid. The examples show how arithmetic performed inside the proof assistant's kernel can support "
        "checked results rather than relying on an external calculation alone."
        "\n\n"
        "https://robertboy18.github.io/TorchLean-Verified-Examples/week-09-floatlib-benchmarks/"
        "\n\nJulien",
    ),
    (
        "A game rewrite driven by faster iteration",
        "Hi,\n\n"
        "The developer of Traction Point explains why he moved the game's code from Zig to C3. Hot reloading "
        "had become central to development, but rebuilding on Windows was taking long enough to interrupt "
        "that workflow."
        "\n\n"
        "The post reports a full C3 build taking around three seconds compared with much longer Zig builds "
        "for this project. It also discusses the language requirements behind the choice, including explicit "
        "memory management, WebAssembly support, and an approachable modding SDK."
        "\n\n"
        "https://www.madrigalgames.com/blog/so-i-rewrote-my-game-in-c3/"
        "\n\nJulien",
    ),
    (
        "The long process of destroying chemical weapons",
        "Hi,\n\n"
        "J. B. Crawford traces the history of chemical-weapons stockpiles and the work required to dispose of "
        "them safely. The essay moves from treaty obligations to the facilities, communities, and engineering "
        "decisions involved in destruction."
        "\n\n"
        "Much of the account concerns what happens after a weapon is taken out of service. Storage, recovery, "
        "and disposal can remain difficult and hazardous for decades, leaving a substantial technical history "
        "beyond the better-known history of weapons development."
        "\n\n"
        "https://computer.rip/2026-11-22-mass-destruction-of-weapons.html"
        "\n\nJulien",
    ),
    (
        "Why a standby system needs real traffic",
        "Hi,\n\n"
        "Benjamin Cane argues that failover systems should be exercised regularly. A standby environment can "
        "look healthy while its database connections go stale, credentials expire, or network rules change "
        "unnoticed."
        "\n\n"
        "The post also explains why active-active operation doesn't remove every problem: the remaining "
        "environments still need to handle the load after a failure. It makes a practical case for testing "
        "the actual transition and resulting traffic, rather than relying only on readiness checks."
        "\n\n"
        "https://bencane.com/posts/2026-11-25-failover-often/"
        "\n\nJulien",
    ),
    (
        "What researchers found in household dust",
        "Hi,\n\n"
        "A Dutch-German research team analyzed dust collected from 105 households and found microscopic "
        "plastic particles across the samples. PET, a material used in bottles and textiles, was especially "
        "prevalent."
        "\n\n"
        "The report explains how passive dust collection was combined with laboratory analysis and repeated "
        "sampling. It documents exposure in ordinary indoor environments, while noting that the consequences "
        "of micro- and nanoplastics in household dust remain an area of research."
        "\n\n"
        "https://idw-online.de/en/news881452"
        "\n\nJulien",
    ),
    (
        "A rotating family code to check unexpected calls",
        "Hi,\n\n"
        "Terence Eden proposes using a shared time-based authentication code to help check whether an "
        "unexpected caller is really a family member. Each person scans the same setup code, and both sides "
        "verify part of the current number."
        "\n\n"
        "The post includes a setup guide and an unusually clear discussion of its limits. Compromised phones, "
        "coercion, interception, and the fact that any family member shares the same secret all remain "
        "possible problems."
        "\n\n"
        "https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/"
        "\n\nJulien",
    ),
    (
        "What a verifiable programming language has to prove",
        "Hi,\n\n"
        "Daniel's essay explores the foundations of a programming language designed for formal verification. "
        "It introduces different kinds of logic and the distinction between a program, its specification, and "
        "the system used to prove the relationship between them."
        "\n\n"
        "One recurring concern is the specification gap: a proof can establish that code matches a "
        "specification even when the specification describes the wrong behavior. The article frames that as a "
        "design problem that a new language needs to acknowledge."
        "\n\n"
        "https://danilafe.com/blog/verifiable_language/"
        "\n\nJulien",
    ),
    (
        "Reading an S3 upload before it finishes",
        "Hi,\n\n"
        "Amazon S3 now supports reading individual parts of a multipart upload as they arrive. The "
        "announcement introduces a GetPart API and an event notification that signals when a part is ready to "
        "read."
        "\n\n"
        "This allows downstream processing to overlap with the rest of an upload instead of waiting for the "
        "whole object. The examples include media ingestion, transcoding, analytics, and transcription, with "
        "support for reading either an entire part or a byte range."
        "\n\n"
        "https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/"
        "\n\nJulien",
    ),
    (
        "A pocket synthesizer transformed by open-source firmware",
        "Hi,\n\n"
        "This review follows the M-Vave FM-1 from a small, inexpensive FM synthesizer into a device with a "
        "growing community of alternative firmware. Owners began by inspecting the hardware and "
        "reverse-engineering the browser-based installation process."
        "\n\n"
        "The article describes projects including Felucca and SLOOP, which extend what the same physical "
        "controls and hardware can do. It pairs a hands-on look at the instrument with the story of the "
        "software community around it."
        "\n\n"
        "https://www.hashbangcode.com/article/m-vave-fm-1-fm-synthesizer-and-success-open-source"
        "\n\nJulien",
    ),
    (
        "Why one radiation event can destroy an electronic device",
        "Hi,\n\n"
        "NC State researchers developed a model for single-event burnout, where a single energetic particle "
        "causes catastrophic damage to a powered semiconductor. Their experiments focused on aluminum nitride "
        "and were compared with results from other materials."
        "\n\n"
        "The explanation involves charge separation creating a localized electric field that triggers an "
        "avalanche of electrons. The researchers describe how understanding that mechanism could help "
        "establish design rules for electronics used in radiation-heavy environments."
        "\n\n"
        "https://news.ncsu.edu/2026/11/why-single-event-burnout-happens/"
        "\n\nJulien",
    ),
    (
        "Bringing old Llamasoft games back to modern iOS",
        "Hi,\n\n"
        "Matt Sephton describes restoring older Llamasoft games that stopped running as operating systems "
        "moved to 64-bit software. His approach translates the original binaries into C and supplies a small "
        "runtime layer for the systems they expected."
        "\n\n"
        "The resulting native apps preserve the original game logic while adapting details such as controls "
        "and screen layout. The post explains the preservation work behind Gridrunner++ and a collection of "
        "nine earlier iOS games."
        "\n\n"
        "https://blog.gingerbeardman.com/2026/11/29/porting-old-llamasoft-games-to-ios/"
        "\n\nJulien",
    ),
    (
        "When a power button becomes a software problem",
        "Hi,\n\n"
        "Marcin Wichary traces the move from physical power switches to buttons that ask a computer to shut "
        "down. That change allows the operating system to finish writing data and perform other cleanup "
        "before power disappears."
        "\n\n"
        "The essay follows the safeguards added when software fails to respond, including holding a button to "
        "force shutdown. It uses familiar shutdown screens and hardware behavior to examine how a seemingly "
        "simple action became an interface with several layers."
        "\n\n"
        "https://unsung.aresluna.org/this-message-has-been-on-the-screen-for-almost-two-hours-now/"
        "\n\nJulien",
    ),
    (
        "What software engineers still do when agents write code",
        "Hi,\n\n"
        "Simon Willison discusses the changing work of software engineering in an appearance on Lenny's "
        "Podcast. His account emphasizes decisions about what to build, which trade-offs to accept, and how "
        "to assess security and performance."
        "\n\n"
        "The linked post includes excerpts and an index of the conversation. Willison argues that experience "
        "still matters when directing coding agents, because producing code is only one part of building "
        "software that other people can depend on."
        "\n\n"
        "https://simonwillison.net/2026/Nov/29/lennys-podcast/"
        "\n\nJulien",
    ),
    (
        "New York's five-year pause on AI chatbot toys",
        "Hi,\n\n"
        "New York has signed a law placing a five-year moratorium on manufacturing, distributing, and selling "
        "toys with integrated internet-connected AI chatbots. The announcement describes toys such as "
        "conversational stuffed animals, dolls, and robots."
        "\n\n"
        "The stated concerns include children's privacy, inappropriate conversations, and emotional "
        "manipulation. The law takes effect 90 days after signing, so the announcement also discusses "
        "products being sold during the period before it begins."
        "\n\n"
        "https://www.governor.ny.gov/news/consumers-begin-their-holiday-shopping-season-governor-hochul-signs-five-year-ban-ai-chatbot"
        "\n\nJulien",
    ),
    (
        "How short can an IPv6 address be?",
        "Hi,\n\n"
        "This post searches for unusually short, usable IPv6 addresses. Because a double colon can stand in "
        "for a run of zero groups, addresses with only the first group filled in are especially compact to "
        "write."
        "\n\n"
        "The author scans the relevant range and reports which addresses responded from different network "
        "locations. The results include a few DNS services and show how reachability can vary depending on "
        "where a request originates."
        "\n\n"
        "https://ache.one/notes/vanity-ipv6"
        "\n\nJulien",
    ),
    (
        "Generating ultraviolet light on a tiny chip",
        "Hi,\n\n"
        "Harvard-led researchers demonstrated a compact device that converts red light into ultraviolet light "
        "on a thin-film lithium-niobate chip. The report says it produced roughly 120 times the UV power of "
        "previous comparable devices."
        "\n\n"
        "Generating the light within the chip helps address the losses that make miniature UV sources "
        "difficult to build. The proposed applications include smaller quantum-computing systems, atomic "
        "clocks, and sensors, though those are directions for development rather than finished products."
        "\n\n"
        "https://www.sciencedaily.com/releases/2026/11/261126063333.htm"
        "\n\nJulien",
    ),
    (
        "The physics behind Counter-Strike surfing",
        "Hi,\n\n"
        "Andrew Healey explains how Counter-Strike surfing emerges from the game's movement equations. The "
        "key distinction is between total velocity and the amount of velocity pointing in the direction the "
        "player is trying to move."
        "\n\n"
        "The article walks through acceleration, air movement, and the Quake-era origins of the behavior, "
        "with visual explanations. It ends with a surfing bot, connecting the mathematics directly to "
        "movement along the ramps."
        "\n\n"
        "https://healeycodes.com/the-math-behind-counter-strike-surfing"
        "\n\nJulien",
    ),
    (
        "Coffee from a small solar panel",
        "Hi,\n\n"
        "Low-tech Magazine built a coffee maker powered directly by a 100-watt solar panel. The design embeds "
        "a moka pot in a mortar slab with cork insulation and ceramic tiles to reduce heat loss."
        "\n\n"
        "A resistance heater connects to the panel without a battery or charge controller in between. The "
        "guide explains the construction and the brewing process, showing how insulation changes the amount "
        "of electrical power needed for a familiar household task."
        "\n\n"
        "https://solar.lowtechmagazine.com/2025/11/how-to-brew-solar-powered-coffee/"
        "\n\nJulien",
    ),
    (
        "Raspberry Pi OS switches to daily download images",
        "Hi,\n\n"
        "Raspberry Pi is changing its operating-system releases so downloadable images are refreshed daily. "
        "The announcement explains that an older installation image can contain known vulnerabilities before "
        "a new user has applied updates."
        "\n\n"
        "The change brings the initial download closer to the latest patched system, while regular updates "
        "remain necessary afterward. The post also discusses browser vulnerabilities and how they influenced "
        "the contents of the default images."
        "\n\n"
        "https://www.raspberrypi.com/news/a-new-approach-to-raspberry-pi-os-releases/"
        "\n\nJulien",
    ),
    (
        "Turning a Freescale development board into a Macintosh",
        "Hi,\n\n"
        "Brian Benchoff documents getting classic Mac software running on a Freescale PowerPC development "
        "board. The starting point was that these embedded processors share a CPU lineage with some older "
        "Power Macs."
        "\n\n"
        "The write-up examines the hardware assumptions of a New World ROM Macintosh and the work needed to "
        "bridge the differences. It includes the first successful boot and an explanation of why an old "
        "development board could become the basis of a new classic Mac."
        "\n\n"
        "https://bbenchoff.com/pages/Salesforce.html"
        "\n\nJulien",
    ),
    (
        "A letter about entering technical writing",
        "Hi,\n\n"
        "This essay addresses a junior technical writer wondering whether the profession still has a future "
        "as AI handles more drafting. Its central argument is that good documentation depends on information "
        "architecture, context, and collaboration as well as the sentences themselves."
        "\n\n"
        "The author discusses learning through practice and working with more experienced writers. The piece "
        "presents a demanding but constructive view of the work, with attention to the decisions that make "
        "documentation useful."
        "\n\n"
        "https://passo.uno/letter-to-a-junior-tech-writer/"
        "\n\nJulien",
    ),
    (
        "The story of an obscure Intel instruction",
        "Hi,\n\n"
        "The OS/2 Museum investigates FRSTPM, an obscure instruction documented for certain Intel math "
        "coprocessors. Understanding it requires looking at how earlier floating-point hardware tracked "
        "addresses in real and protected modes."
        "\n\n"
        "The article follows the relationship between the processor, coprocessor, and system software as "
        "those modes changed. It's a close examination of a small compatibility detail that makes more sense "
        "once the surrounding hardware history is laid out."
        "\n\n"
        "https://www.os2museum.com/wp/a-completely-useless-instruction/"
        "\n\nJulien",
    ),
    (
        "Cargo drones lift solar panels onto a working factory",
        "Hi,\n\n"
        "Commercial cargo drones carried more than 2,000 solar panels onto the roof of Bentley Motors' paint "
        "shop in Crewe. The reported installation involved 55 tonnes of panels, moved two at a time."
        "\n\n"
        "The roof couldn't accept full pallets, so the flights supplied the installation crew in smaller "
        "loads. The article explains how that structural constraint shaped the method, rather than treating "
        "the drone as a direct replacement for a conventional crane lift."
        "\n\n"
        "https://www.constructionenquirer.com/2026/11/23/heavy-lift-drones-deliver-55-tonnes-of-solar-panels-to-live-site/"
        "\n\nJulien",
    ),
    (
        "The business computer built by a tea-shop company",
        "Hi,\n\n"
        "The LEO Computers Society marks 75 years since the Lyons Electronic Office completed an early "
        "business-computing run. J. Lyons & Co., better known for tea shops and cakes, built the machine to "
        "automate administrative work."
        "\n\n"
        "The account includes recollections of data-entry work and describes the move from calculations done "
        "by teams of clerks to computerized processing. It also reports survey results about how little of "
        "that history is remembered today."
        "\n\n"
        "https://leo-computers.co.uk/news-and-articles/leo-celebrates-75th-anniversary-but-80-of-britons-are-not-familiar-with-the-worlds-first-business-computer/"
        "\n\nJulien",
    ),
    (
        "Mapping the invisible handles in design tools",
        "Hi,\n\n"
        "Steve Ruiz compared the hover areas used to resize and rotate selections in several design "
        "applications. Instead of guessing by moving the mouse manually, he used a script to scan a grid and "
        "record where the cursor changed."
        "\n\n"
        "The resulting maps expose surprisingly different shapes and priorities for edges, corners, and "
        "rotation controls. The post makes a usually invisible part of interface design visible enough to "
        "compare directly."
        "\n\n"
        "https://tldraw.dev/blog/a-review-of-design-tool-hover-areas"
        "\n\nJulien",
    ),
    (
        "Tilapia have another set of jaws in their throat",
        "Hi,\n\n"
        "This natural-history essay looks at the pharyngeal jaws inside tilapia. In addition to the familiar "
        "jaws at the mouth, these fish have another set deeper in the throat that helps handle food."
        "\n\n"
        "The article connects that anatomy to the range of foods tilapia can eat and compares it with related "
        "structures in other vertebrates. It's an accessible explanation of an unusual feature hidden inside "
        "a very familiar fish."
        "\n\n"
        "https://signoregalilei.com/2026/11/01/tilapia-are-multi-jawed-monsters/"
        "\n\nJulien",
    ),
    (
        "A closer look at the rough edges in Disk Utility",
        "Hi,\n\n"
        "Howard Oakley reviews recurring problems in macOS Disk Utility, from formatting failures to "
        "difficulties creating disk images. The article describes specific interface behavior rather than "
        "just making a general complaint about the app."
        "\n\n"
        "One example involves a size field returning to its default and a dialog becoming difficult to "
        "control with a trackpad. The post follows how older bugs and newer interface changes can combine in "
        "a utility used for essential storage tasks."
        "\n\n"
        "https://eclecticlight.co/2026/11/28/disk-utility-needs-loving-care-and-attention/"
        "\n\nJulien",
    ),
    (
        "Using Lua to express database queries",
        "Hi,\n\n"
        "This post explores using Lua as a front end for a query system instead of designing another parser. "
        "Relational operators build syntax-tree nodes, which are then passed to a Rust backend for execution."
        "\n\n"
        "The approach borrows Lua's variables and expressions while avoiding the cost of calling back into "
        "Lua for every database row. The examples show how an existing embedded language can provide a small "
        "query notation with its own trade-offs."
        "\n\n"
        "https://remy.wang/blog/lua-ql.html"
        "\n\nJulien",
    ),
    (
        "Hair dye as an experimental EEG interface",
        "Hi,\n\n"
        "Researchers are exploring conductive polymer dyes that turn hair into an interface for recording "
        "electrical signals. IEEE Spectrum describes the approach as a possible alternative to some of the "
        "gel and equipment used in conventional EEG recording."
        "\n\n"
        "The work is still experimental. The article discusses insulating coatings to prevent signals from "
        "mixing, along with unresolved questions about movement, sweat, washing, hair growth, long-term "
        "stability, and repeated-use safety."
        "\n\n"
        "https://spectrum.ieee.org/hair-dye-eeg-electroencephalography"
        "\n\nJulien",
    ),
    (
        "A different way to connect transformer layers",
        "Hi,\n\n"
        "Google Research describes DeepCrossAttention, an architecture that lets transformer layers "
        "dynamically draw on outputs from earlier layers. Instead of combining those representations through "
        "a fixed addition, it learns how to select and route them."
        "\n\n"
        "The researchers report comparable model quality with faster training in their experiments, including "
        "results up to three times faster. The post explains the architecture and the reported comparisons "
        "rather than presenting the speedup as a guarantee for every model."
        "\n\n"
        "https://research.google/blog/supercharging-transformer-residual-connections/"
        "\n\nJulien",
    ),
    (
        "Hera examines the crater left by DART",
        "Hi,\n\n"
        "ESA's Hera mission has imaged Dimorphos after NASA's DART impact. The report describes a "
        "stadium-sized crater flattening one face of the asteroid, chaotic tumbling, and numerous boulders "
        "around the asteroid pair."
        "\n\n"
        "Earth-based observations had already measured the change in the small asteroid's orbit. These closer "
        "images address a different question: what physically happened to its surface and rotation when the "
        "spacecraft struck it."
        "\n\n"
        "https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-reveals-stadium-sized-asteroid-crater-left-after-spacecraft-impact"
        "\n\nJulien",
    ),
    (
        "One loom that can switch between textile techniques",
        "Hi,\n\n"
        "Cornell researchers built a prototype loom called Kneadix that can move between weaving, braiding, "
        "and knitting-like patterns. Its yarn carriers can change roles while a fabric is being made."
        "\n\n"
        "The article explains the rotating gears, adjustable comb, and tension-control system behind the "
        "design. Combining techniques in one piece could allow different parts of a textile to have different "
        "properties, such as stability, stretch, or curved edges."
        "\n\n"
        "https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding"
        "\n\nJulien",
    ),
)


def generate_content():
    subject, body = random.choice(MESSAGES)
    return subject, body + "\n"
