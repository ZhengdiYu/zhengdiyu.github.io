"""Site content. Edit this file, then run:  python _build/build.py

Everything on the three pages (home, publications, projects) is generated from here.
Abstracts and BibTeX live in _build/abstracts.json, keyed by publication id.
"""

SITE = {
    "name": "Zhengdi Yu",
    "url": "https://zhengdiyu.github.io/",
    "role": "PhD Student",
    "org": "Imperial College London",
    "updated": "December 2026",
    "year": 2026,
    "scholar": "https://scholar.google.com/citations?user=yo6O6MMAAAAJ&hl=en",
    "dblp": "https://dblp.org/pid/286/8249.html",
    "github": "https://github.com/ZhengdiYu",
    "linkedin": "https://www.linkedin.com/in/zhengdi-yu/",
    "x": "https://x.com/Zhengdi_Yu",
    "bluesky": "https://bsky.app/profile/zhengdiyu.bsky.social",
    "researchgate": "https://www.researchgate.net/profile/Zhengdi-Yu",
    # Emails are split so scrapers can't read them; JS assembles user@domain.
    "emails": [
        ("z.yu23", "imperial.ac.uk", "preferred"),
        ("ZhengdiYu", "hotmail.com", ""),
    ],
    "address": [
        "554 Huxley Building",
        "Imperial College London",
        "Exhibition Rd, South Kensington",
        "London SW7 2AZ, United Kingdom",
    ],
    "globe": "https://mapmyvisitors.com/globe.js?d=lqU428CnDfA9HHk2CpblO9f9Qt5BMCmEsNOq_dybG5o",  # MapMyVisitors (ClustrMaps is defunct)
}

BIO = [
    'I am a PhD student in the <a href="https://circle-group.github.io/">CIRCLE Group</a> at '
    '<a href="https://www.imperial.ac.uk/">Imperial College London</a>, supervised by '
    '<a href="https://tolgabirdal.github.io/">Prof. Tolga Birdal</a> and working with '
    '<a href="https://scholar.google.com/citations?user=QKOH5iYAAAAJ&hl=en">Prof. Stefanos Zafeiriou</a>, and a research intern at '
    '<a href="https://www.epicgames.com/">Epic Games</a>. I study how hands and human bodies move and interact with '
    'objects, building geometric models that recover and generate 4D human motion, hand–object and human–object '
    'interactions from real-world video.',
    'Previously, I was a research intern at <a href="https://ailab.tencent.com/ailab/en/index/">Tencent AI Lab</a> with '
    '<a href="https://shaoli-huang.github.io/">Dr. Shaoli Huang</a> and <a href="https://juewang725.github.io/">Dr. Jue Wang</a>, '
    'and obtained my MRes at <a href="https://www.dur.ac.uk/">Durham University</a> under '
    '<a href="https://breckon.org/toby/">Prof. Toby Breckon</a>.',
]

INTERESTS = ["4D Human & Hand Motion", "Geometric Motion Priors", "Hand & Human–Object Interaction",
             "Parametric Models", "Spatial Intelligence"]

AFFILIATIONS = [
    ("Imperial College London", "https://www.imperial.ac.uk/", "assets/media/logos/imperial.png", "PhD · 2023–"),
    ("Epic Games", "https://www.epicgames.com/", "https://upload.wikimedia.org/wikipedia/commons/3/31/Epic_Games_logo.svg", "Research Intern · 2025–"),
    ("Tencent AI Lab", "https://ailab.tencent.com/ailab/en/index/", "assets/media/logos/tencent.png", "Research Intern · 2022–23"),
    ("Durham University", "https://www.dur.ac.uk/", "assets/media/logos/durham.png", "MRes · 2023"),
]

# Experience section (home page), shown in this order.
EXPERIENCE = [
    dict(kind="academia", org="Imperial College London", url="https://www.imperial.ac.uk/", logo="assets/media/logos/imperial.png",
         role="PhD in Computing", when="2023–present"),
    dict(kind="academia", org="Imperial College London", url="https://www.imperial.ac.uk/", logo="assets/media/logos/imperial.png",
         role="Research Assistant", when="2023–present"),
    dict(kind="industry", org="Epic Games", url="https://www.epicgames.com/",
         logo="https://upload.wikimedia.org/wikipedia/commons/3/31/Epic_Games_logo.svg",
         role="Research Intern", when="2026–present"),
    dict(kind="industry", org="Meshcapade", url="https://meshcapade.com/", logo="assets/media/meshcapade_mark.png",
         role="Research Intern", when="2025–2026"),
    dict(kind="industry", org="Tencent AI Lab", url="https://ailab.tencent.com/ailab/en/index/", logo="assets/media/logos/tencent.png",
         role="Research Intern", when="2022–2023"),
    dict(kind="academia", org="Durham University", url="https://www.dur.ac.uk/", logo="assets/media/logos/durham.png",
         role="MRes in Computer Science", when="2021–2023"),
]

# kind: paper | award | career | edu.  `text` may contain HTML.
NEWS = [
    ("09/2026", "paper", '<a href="https://circle-group.github.io/research/HaNDF/">HaNDF</a>, object-conditioned neural hand distance fields, accepted to <strong>NeurIPS 2026</strong>.'),
    ("02/2026", "award", '<a href="https://circle-group.github.io/research/NRMF/">NRMF</a> accepted to <strong>CVPR 2026</strong> as a <em class="hl">Highlight · top 12.3%</em>.'),
    ("09/2025", "award", '<a href="https://ophnet-3d.github.io/">OphNet-3D</a> accepted to <strong>NeurIPS 2025</strong> as a <em class="hl">Spotlight</em>.'),
    ("09/2025", "career", 'Joined <a href="https://www.epicgames.com/">Epic Games</a> as a research intern.'),
    ("09/2025", "paper", '<a href="https://arxiv.org/abs/2509.09667">Geometric Neural Distance Fields for Learning Human Motion Priors</a> is on arXiv.'),
    ("03/2025", "award", '<a href="https://dyn-hamr.github.io/">Dyn-HaMR</a> accepted to <strong>CVPR 2025</strong> as a <em class="hl">Highlight · top 13.5%</em>.'),
    ("05/2024", "paper", '<a href="https://signavatars.github.io/">SignAvatars</a> accepted to <strong>ECCV 2024</strong>.'),
    ("12/2023", "career", 'Joined the <a href="https://circle-group.github.io/">CIRCLE Group</a> at Imperial College London as a PhD student.'),
    ("10/2023", "paper", '<a href="https://arxiv.org/abs/2311.06018">U3DS³</a> accepted to <strong>WACV 2024</strong>.'),
    ("04/2023", "edu", 'Obtained my MRes in Computer Science from <a href="https://www.dur.ac.uk/">Durham University</a>.'),
    ("02/2023", "paper", '<a href="https://semanticdh.github.io/ACR/">ACR</a> accepted to <strong>CVPR 2023</strong>.'),
    ("04/2022", "paper", '<a href="https://arxiv.org/abs/2204.09138">RangeUDF</a> is on arXiv.'),
    ("02/2022", "career", 'Joined <a href="https://ailab.tencent.com/ailab/en/index/">Tencent AI Lab</a> (Visual Computing Centre) as a research intern.'),
    ("07/2021", "paper", '<a href="https://arxiv.org/abs/2103.01055">P2-Net</a> accepted to <strong>ICCV 2021</strong>.'),
]
NEWS_VISIBLE = 6  # rest hidden behind "Show all"

TB = '<a href="https://tolgabirdal.github.io/">Tolga Birdal</a>'
SZ = '<a href="https://scholar.google.com/citations?user=QKOH5iYAAAAJ&hl=en">Stefanos Zafeiriou</a>'
BRECKON = '<a href="https://breckon.org/toby/">Toby P. Breckon</a>'
ME = "<b>Zhengdi Yu</b>"

# media: (kind, src, poster)  kind = "video" | "image"
PUBS = [
    dict(id="liu2026handf", year=2026, short="HaNDF",
         title="HaNDF: Object-Conditioned Geometric Neural Hand Distance Fields",
         authors=["Zuhao Liu", "Melih Darcan", ME, "Riza Alp Guler", TB],
         venue="NeurIPS 2026", badge=None,
         tldr="An object-conditioned geometric hand pose prior for denoising, completion, generation and hand recovery.",
         media=("image", "assets/media/handf.jpg", None),
         links=[("Project", "https://circle-group.github.io/research/HaNDF/"),
                ("Paper", "https://arxiv.org/abs/2611.08578"),
                ("Code", "https://github.com/circle-group/HaNDF")],
         first=False, selected=True),
    dict(id="yu2025nrmf", year=2026, short="NRMF",
         title="Geometric Neural Distance Fields for Learning Human Motion Priors",
         authors=[ME, '<a href="https://www.simofoti.com/">Simone Foti</a>',
                  '<a href="https://scholar.google.com/citations?user=C7DtSzYAAAAJ&hl=en">Linguang Zhang</a>',
                  '<a href="https://scholar.google.com/citations?user=GzX462kAAAAJ&hl=en">Amy Zhao</a>',
                  '<a href="https://scholar.google.com/citations?user=9HoiYnYAAAAJ&hl=en">Cem Keskin</a>', SZ, TB],
         venue="CVPR 2026", badge="Highlight · top 12.3%",
         tldr="A higher-order generative human motion prior built from neural distance fields on the product space of rotations, velocities and accelerations, enabling robust, temporally consistent, physically plausible 3D motion recovery.",
         media=("image", "assets/media/nrmf.jpg", None),
         links=[("Project", "https://circle-group.github.io/research/NRMF/"),
                ("Paper", "https://arxiv.org/abs/2509.09667"),
                ("Code", "https://github.com/ZhengdiYu/NRMF")],
         first=True, selected=True),
    dict(id="yu2025dynhamr", year=2025, short="Dyn-HaMR",
         title="Dyn-HaMR: Recovering 4D Interacting Hand Motion from a Dynamic Camera",
         authors=[ME, SZ, TB],
         venue="CVPR 2025", badge="Highlight · top 13.5%",
         tldr="The first approach to reconstruct 4D global hand motion from monocular videos recorded by dynamic cameras in the wild.",
         media=("video", "assets/media/dynhamr.mp4", "assets/media/dynhamr.jpg"),
         links=[("Project", "https://dyn-hamr.github.io/"),
                ("Paper", "https://arxiv.org/abs/2412.12861"),
                ("Code", "https://github.com/ZhengdiYu/Dyn-HaMR")],
         first=True, selected=True),
    dict(id="hu2025ophnet_3d", year=2025, short="OphNet-3D",
         title="Towards Dynamic 3D Reconstruction of Hand-Instrument Interaction in Ophthalmic Surgery",
         authors=['<a href="https://scholar.google.com/citations?user=a3EydJMAAAAJ&hl=en">Ming Hu</a>*', "<b>Zhengdi Yu</b>*",
                  "Feilong Tang", "Kaiwen Chen", "Yulong Li",
                  '<a href="https://imranrazzak.github.io/">Imran Razzak</a>',
                  '<a href="https://junjun2016.github.io/">Junjun He</a>', TB, "Kaijing Zhou",
                  '<a href="https://zongyuange.github.io/">Zongyuan Ge</a>'],
         note="* equal contribution",
         venue="NeurIPS 2025", badge="Spotlight",
         tldr="The first extensive RGB-D dynamic 3D reconstruction dataset for ophthalmic surgery: 7.1M frames with dense MANO hands and 6-DoF instrument poses.",
         media=("image", "assets/media/ophnet.jpg", None),
         links=[("Project", "https://ophnet-3d.github.io/"),
                ("Paper", "https://arxiv.org/abs/2505.17677"),
                ("Code", "https://github.com/minghu0830/OphNet-3D")],
         first=True, selected=True),
    dict(id="yu2024signavatars", year=2024, short="SignAvatars",
         title="SignAvatars: A Large-scale 3D Sign Language Holistic Motion Dataset and Benchmark",
         authors=[ME, '<a href="https://shaoli-huang.github.io/">Shaoli Huang</a>&dagger;',
                  '<a href="https://cyk990422.github.io/YongkangCheng.github.io/">Yongkang Cheng</a>', TB],
         venue="ECCV 2024", badge=None,
         tldr="The first large-scale 3D sign language holistic motion dataset and benchmark: 70k videos, 153 signers, 8.34M frames.",
         media=("image", "assets/media/signavatars.jpg", None),
         links=[("Project", "https://signavatars.github.io/"),
                ("Paper", "https://arxiv.org/abs/2310.20436"),
                ("Code", "https://github.com/ZhengdiYu/SignAvatars"),
                ("Dataset", "https://docs.google.com/forms/d/e/1FAIpQLSc6xQJJMf_R4xJ1sIwDL6FBIYw4HbVVv_HUgCqeiguWX5XGPg/viewform")],
         first=True, selected=True),
    dict(id="liu2024u3ds3", year=2024, short="U3DS³",
         title="U3DS³: Unsupervised 3D Semantic Scene Segmentation",
         authors=["Jiaxu Liu", ME, '<a href="http://hubertshum.com/">Hubert P. H. Shum</a>', BRECKON],
         venue="WACV 2024", badge=None,
         tldr="The first attempt towards fully unsupervised 3D semantic segmentation of holistic scenes via region growing.",
         media=("video", "assets/media/u3ds3.mp4", "assets/media/u3ds3.jpg"),
         links=[("Paper", "https://arxiv.org/abs/2311.06018"),
                ("Video", "https://www.youtube.com/watch?v=X_NLmoh5Q0c"),
                ("DOI", "https://ieeexplore.ieee.org/document/10484048")],
         first=False, selected=False),
    dict(id="chen2024decomposed", year=2024, short="Decomp",
         title="Decomposable Human Motion Prior for Video Pose Estimation via Adversarial Training",
         authors=["Wenshuo Chen", '<a href="https://scholar.google.com/citations?user=C1mGOWIAAAAJ&hl=zh-CN">Xiang Zhou</a>',
                  ME, "Weixi Gu", '<a href="https://www.sigs.tsinghua.edu.cn/zk_en/main.htm">Kai Zhang</a>'],
         venue="FICC 2024", badge=None,
         tldr="An adversarial framework that decomposes holistic motion priors into independent joint-wise priors.",
         media=("image", "assets/media/decomp.jpg", None),
         links=[("Paper", "https://arxiv.org/abs/2305.18743")],
         first=False, selected=False),
    dict(id="yu2023acr", year=2023, short="ACR",
         title="ACR: Attention Collaboration-based Regressor for Arbitrary Two-Hand Reconstruction",
         authors=[ME, '<a href="https://shaoli-huang.github.io/">Shaoli Huang</a>&dagger;',
                  '<a href="http://fangchen.org/">Chen Fang</a>', BRECKON,
                  '<a href="https://juewang725.github.io/">Jue Wang</a>'],
         venue="CVPR 2023", badge=None,
         tldr="The first one-stage arbitrary hand reconstruction method using only a monocular RGB image as input.",
         media=("video", "assets/media/acr.mp4", "assets/media/acr.jpg"),
         links=[("Project", "https://semanticdh.github.io/ACR/"),
                ("Paper", "https://arxiv.org/abs/2303.05938"),
                ("Supp.", "https://semanticdh.github.io/ACR/static/pdfs/supplementary_material.pdf"),
                ("Code", "https://github.com/ZhengdiYu/Arbitrary-Hands-3D-Reconstruction")],
         first=True, selected=True),
    dict(id="wang2022rangeudf", year=2022, short="RangeUDF",
         title="RangeUDF: Semantic Surface Reconstruction from 3D Point Clouds",
         authors=['<a href="https://bingcs.github.io/">Bing Wang</a>', ME,
                  '<a href="https://yang7879.github.io/">Bo Yang</a>',
                  '<a href="https://sites.google.com/site/firmamentqj/">Jie Qin</a>', BRECKON,
                  '<a href="https://scholar.google.com/citations?user=z84rLjoAAAAJ&hl=en">Lin Shao</a>',
                  '<a href="https://www.cs.ox.ac.uk/people/niki.trigoni/">Niki Trigoni</a>',
                  '<a href="https://www.cs.ox.ac.uk/people/andrew.markham/">Andrew Markham</a>'],
         venue="arXiv 2022", badge=None,
         tldr="An implicit network recovering both geometry and semantics of continuous 3D scene surfaces from point clouds.",
         media=("video", "assets/media/rangeudf.mp4", "assets/media/rangeudf.jpg"),
         links=[("Paper", "https://arxiv.org/abs/2204.09138"),
                ("Code", "https://github.com/ZhengdiYu/RangeUDF")],
         first=False, selected=False),
    dict(id="wang2021p2", year=2021, short="P2-Net",
         title="P2-Net: Joint Description and Detection of Local Features for Pixel and Point Matching",
         authors=['<a href="https://bingcs.github.io/">Bing Wang</a>', "Changhao Chen", "Zhaopeng Cui",
                  '<a href="https://sites.google.com/site/firmamentqj/">Jie Qin</a>', "Chris Xiaoxuan Lu", ME,
                  "Peijun Zhao", "Zhen Dong", "Fan Zhu",
                  '<a href="https://www.cs.ox.ac.uk/people/niki.trigoni/">Niki Trigoni</a>',
                  '<a href="https://www.cs.ox.ac.uk/people/andrew.markham/">Andrew Markham</a>'],
         venue="ICCV 2021", badge=None,
         tldr="Establishing fine-grained correspondences between 2D images and 3D point clouds.",
         media=("image", "assets/media/p2net.jpg", None),
         links=[("Paper", "https://arxiv.org/abs/2103.01055"),
                ("Code", "https://github.com/ZhengdiYu/P2-Net")],
         first=False, selected=False),
]

THESIS = dict(id="yu20233d",
              title="3D Representation Learning for Shape Reconstruction and Understanding",
              venue="MRes Thesis · Durham University · 2023",
              links=[("Thesis", "https://etheses.dur.ac.uk/15105/")])

PROJECTS = [
    dict(title="Full-body Motion Capture System", org="Tencent AI Lab", year="2023",
         tag="Key program",
         summary="A real-time, full-body motion-capture system built on holistic 3D pose estimation of face, "
                 "hands and body, based on my 3D pose estimation research at Tencent AI Lab and developed for "
                 "commercial use at Tencent. Built independently with Blender and Unreal Engine 4.",
         media=("video", "assets/media/mocap.mp4", "assets/media/mocap.jpg"),
         links=[("Demo 1", "https://youtu.be/ByQWcLgiSdY"), ("Demo 2", "https://youtu.be/2VxXxU9Jodw")]),
    dict(title="Virtual World for Interaction", org="Tencent AI Lab", year="2023",
         tag="3D simulation",
         summary="3D simulation for visualising hand interactions, based on my research on interacting two-hand "
                 "reconstruction (ACR) at Tencent AI Lab.",
         media=("video", "assets/media/hoi.mp4", "assets/media/hoi.jpg"),
         links=[("Demo", "https://www.youtube.com/watch?v=VL287C0xbNY")]),
]

SHOWREEL = ["projects/videos/1.mp4", "projects/videos/2.mp4"]

PLATFORMS = [("Blender", "https://www.blender.org/", "assets/media/logos/blender.png"),
             ("Unity", "https://unity.com/", "assets/media/logos/unity.png"),
             ("Unreal Engine", "https://www.unrealengine.com/", "assets/media/logos/ue.png")]
