"""Render Persian counterparts of the English academic profile and publications."""

from html import escape
from html.parser import HTMLParser


FA = {
    "Career": "سوابق",
    "Research": "پژوهش",
    "Projects": "طرح‌ها",
    "Publications": "آثار منتشرشده",
    "About": "درباره من",
    "Afshin Fouladi": "افشین فولادی",
    "Afshin Fouladi | Flood Risk and Disaster Resilience": "افشین فولادی | ریسک سیلاب و تاب‌آوری در برابر سوانح",
    "Afshin Fouladi, Senior Research Fellow at RMIT University. Research on flood risk, water resources engineering and disaster resilience.": "افشین فولادی، پژوهشگر ارشد دانشگاه RMIT، در زمینه ریسک سیلاب، مهندسی منابع آب و تاب‌آوری در برابر سوانح پژوهش می‌کند.",
    "Senior Research Fellow · RMIT University": "پژوهشگر ارشد · دانشگاه RMIT",
    "My research focuses on flood risk, water resources engineering and disaster resilience, combining hydrological and hydraulic modelling, geospatial analysis, machine learning and post-disaster field surveys. I have over ten years of academic and industry experience.": "پژوهش من بر ریسک سیلاب، مهندسی منابع آب و تاب‌آوری در برابر سوانح متمرکز است و مدل‌سازی هیدرولوژیکی و هیدرولیکی، تحلیل مکانی، یادگیری ماشین و پیمایش‌های میدانی پس از سانحه را تلفیق می‌کند. بیش از ده سال سابقه فعالیت دانشگاهی و صنعتی دارم.",
    "RMIT Repository": "مخزن پژوهشی RMIT",
    "LinkedIn": "لینکدین",
    "Google Scholar": "گوگل اسکالر",
    "ResearchGate": "ریسرچ‌گیت",
    "Afshin Fouladi speaking at a lectern": "افشین فولادی در حال سخنرانی پشت تریبون",
    "Presenting at the 2023 Floodplain Management Australia National Conference in Sydney.": "ارائه در همایش ملی سال ۲۰۲۳ انجمن مدیریت سیلاب‌دشت استرالیا (FMA) در سیدنی.",
    "Skip to content": "رفتن به محتوای اصلی",
    "Main navigation": "ناوبری اصلی",
    "فارسی": "English",
    "Research Interests": "زمینه‌های پژوهشی",
    "Hydrological and hydraulic modelling": "مدل‌سازی هیدرولوژیکی و هیدرولیکی",
    "Catchment runoff, river flow and floodplain inundation.": "رواناب حوضه آبریز، جریان رودخانه و آب‌گرفتگی سیلاب‌دشت.",
    "Flood hazard and risk mapping": "تهیه نقشه‌های مخاطره و ریسک سیلاب",
    "Earth observation, GIS, machine learning and weak-line screening.": "سنجش از دور، سامانه اطلاعات جغرافیایی، یادگیری ماشین و شناسایی نقاط ضعف سیل‌بندها.",
    "Flood vulnerability and economic losses": "آسیب‌پذیری و خسارت‌های اقتصادی سیلاب",
    "Stage–damage functions, business interruption and clean-up costs.": "توابع عمق–خسارت، وقفه در فعالیت کسب‌وکارها و هزینه‌های پاک‌سازی.",
    "Intangible flood impacts and recovery": "آثار ناملموس سیلاب و بازیابی پس از آن",
    "Health, wellbeing, education and community recovery.": "سلامت، بهزیستی، آموزش و بازیابی جوامع.",
    "Flood mitigation and disaster resilience": "کاهش خسارت سیلاب و تاب‌آوری در برابر سوانح",
    "Preparedness, adaptation and cost-effective mitigation.": "آمادگی، سازگاری و کاهش مقرون‌به‌صرفه خسارت سیلاب.",
    "River hydraulics and sediment transport": "هیدرولیک رودخانه و انتقال رسوب",
    "Knickpoint migration, channel-bed dynamics and stabilisation.": "مهاجرت نقاط شکست شیب، پویایی و تثبیت بستر رودخانه.",
    "Academic Qualifications": "مدارک تحصیلی",
    "PhD in Civil Engineering": "دکتری مهندسی عمران",
    "Water Engineering & Hydraulic Structures": "مهندسی آب و سازه‌های هیدرولیکی",
    "RMIT University, Melbourne, Australia · 2019–2023": "دانشگاه RMIT، ملبورن، استرالیا · ۲۰۱۹ تا ۲۰۲۳",
    "Research topic: Cost-Effective Flood Mitigation Strategies: Implementation Requirements": "موضوع پژوهش: راهبردهای مقرون‌به‌صرفه کاهش خسارت سیلاب و الزامات اجرای آن‌ها",
    "MSc in Civil Engineering": "کارشناسی ارشد مهندسی عمران",
    "Water Engineering": "مهندسی آب",
    "Ferdowsi University of Mashhad, Iran · 2011–2014": "دانشگاه فردوسی مشهد، ایران · ۲۰۱۱ تا ۲۰۱۴",
    "Research topic: Investigation of Knickpoint Migration in Rivers and Stabilisation Methods": "موضوع پژوهش: بررسی مهاجرت نقاط شکست شیب در رودخانه‌ها و روش‌های تثبیت آن‌ها",
    "BSc in Civil Engineering": "کارشناسی مهندسی عمران",
    "Islamic Azad University, Mashhad Branch, Iran · 2006–2010": "دانشگاه آزاد اسلامی، واحد مشهد، ایران · ۲۰۰۶ تا ۲۰۱۰",
    "Academic Experience": "سوابق دانشگاهی",
    "Research Fellow": "پژوهشگر",
    "RMIT University, Melbourne, Australia · Jul 2025–present": "دانشگاه RMIT، ملبورن، استرالیا · از ژوئیهٔ ۲۰۲۵ تاکنون",
    "Co-investigator on flood impacts, vulnerability assessment and post-disaster recovery.": "همکار پژوهشی در زمینه آثار سیلاب، ارزیابی آسیب‌پذیری و بازیابی پس از سانحه.",
    "Postdoctoral Researcher": "پژوهشگر پسادکتری",
    "K. N. Toosi University of Technology, Tehran, Iran · Oct 2024–Mar 2026": "دانشگاه صنعتی خواجه نصیرالدین طوسی، تهران، ایران · اکتبر ۲۰۲۴ تا مارس ۲۰۲۶",
    "Chief investigator developing the SIAVASH and FARHAD flood modelling frameworks.": "پژوهشگر اصلی طرح توسعه چارچوب‌های مدل‌سازی سیلاب سیاوش و فرهاد.",
    "Research Assistant": "دستیار پژوهشی",
    "RMIT University, Melbourne, Australia · Jan 2022–Dec 2023": "دانشگاه RMIT، ملبورن، استرالیا · ژانویهٔ ۲۰۲۲ تا دسامبر ۲۰۲۳",
    "Co-investigator on post-flood field surveys and empirical flood damage modelling.": "همکار پژوهشی در پیمایش‌های میدانی پس از سیلاب و مدل‌سازی تجربی خسارت سیلاب.",
    "Teaching Experience": "سوابق تدریس",
    "Sessional Lecturer": "مدرس حق‌التدریس",
    "RMIT University, Melbourne, Australia · Jan 2021–present": "دانشگاه RMIT، ملبورن، استرالیا · از ژانویهٔ ۲۰۲۱ تاکنون",
    "Structural Refurbishment & Retrofitting (CIVE1224) · 2025–present": "بازسازی و مقاوم‌سازی سازه‌ها (CIVE1224) · از ۲۰۲۵ تاکنون",
    "Construction Management (CIVE1149) · 2023–present": "مدیریت ساخت (CIVE1149) · از ۲۰۲۳ تاکنون",
    "Complex Structural Analysis (CIVE1143) · 2021–2023": "تحلیل سازه‌های پیچیده (CIVE1143) · ۲۰۲۱ تا ۲۰۲۳",
    "Structural Analysis (CIVE1188) · 2021–2023": "تحلیل سازه‌ها (CIVE1188) · ۲۰۲۱ تا ۲۰۲۳",
    "Teaching Assistant": "دستیار آموزشی",
    "K. N. Toosi University of Technology, Tehran, Iran · Jan 2025–Jul 2026": "دانشگاه صنعتی خواجه نصیرالدین طوسی، تهران، ایران · ژانویهٔ ۲۰۲۵ تا ژوئیهٔ ۲۰۲۶",
    "Fluid Mechanics · 2025–2026": "مکانیک سیالات · ۲۰۲۵ تا ۲۰۲۶",
    "Open-Channel Hydraulics · 2025–2026": "هیدرولیک کانال‌های روباز · ۲۰۲۵ تا ۲۰۲۶",
    "Projects & Tools": "طرح‌ها و ابزارها",
    "Research Projects": "طرح‌های پژوهشی",
    "Understanding Intangible Flood Costs and Impacts": "شناخت هزینه‌ها و آثار ناملموس سیلاب",
    "Natural Hazards Research Australia · 2025–2028": "مرکز پژوهش مخاطرات طبیعی استرالیا · ۲۰۲۵ تا ۲۰۲۸",
    "Assessment of intangible flood impacts, clean-up costs and caravan park vulnerability.": "ارزیابی آثار ناملموس سیلاب، هزینه‌های پاک‌سازی و آسیب‌پذیری پارک‌های کاروان.",
    "View the NHRA project": "مشاهده طرح در وب‌سایت مرکز پژوهش مخاطرات طبیعی استرالیا",
    "Numerical Flood Modelling with a Focus on Enhancing Predictive Accuracy": "مدل‌سازی عددی سیلاب با تمرکز بر افزایش دقت پیش‌بینی",
    "ISTI Connect · 2024–2026": "برنامه کانکت · ۲۰۲۴ تا ۲۰۲۶",
    "Development of the SIAVASH and FARHAD flood hazard and risk mapping frameworks.": "توسعه چارچوب‌های سیاوش و فرهاد برای تهیه نقشه‌های مخاطره و ریسک سیلاب.",
    "Visit ISTI Connect": "وب‌سایت برنامه کانکت",
    "Water Matters Lab": "آزمایشگاه مسائل آب",
    "Impacts of the 2022 Northern Rivers Floods on Businesses, NSW": "آثار سیلاب‌های سال ۲۰۲۲ بر کسب‌وکارهای نورثرن ریورز، نیو ساوت ولز",
    "Geoscience Australia · 2023–2024": "سازمان زمین‌شناسی استرالیا · ۲۰۲۳ تا ۲۰۲۴",
    "Surveys of 223 businesses across 14 towns and empirical stage–damage functions.": "پیمایش ۲۲۳ کسب‌وکار در ۱۴ شهر و توسعه توابع تجربی عمق–خسارت.",
    "Read the stage–damage study": "مطالعه مقاله توابع عمق–خسارت",
    "Flood Impacts in Tweed Shire, NSW": "آثار سیلاب در تویید شایر، نیو ساوت ولز",
    "Geoscience Australia · 2022–2023": "سازمان زمین‌شناسی استرالیا · ۲۰۲۲ تا ۲۰۲۳",
    "Post-flood assessment of building and business damage.": "ارزیابی خسارت ساختمان‌ها و کسب‌وکارها پس از سیلاب.",
    "View the Geoscience Australia survey resource": "مشاهده اطلاعات پیمایش در وب‌سایت سازمان زمین‌شناسی استرالیا",
    "Tools": "ابزارها",
    "SIAVASH–FARHAD WebGIS": "سامانه وب‌جی‌آی‌اس سیاوش و فرهاد",
    "Browser-based flood hazard, risk and scenario mapping.": "تهیه نقشه‌های مخاطره و ریسک سیلاب و سناریوهای مختلف در مرورگر.",
    "Open WebGIS": "باز کردن سامانه وب‌جی‌آی‌اس",
    "SIAVASH–FARHAD QGIS plugin": "افزونه سیاوش و فرهاد برای QGIS",
    "Integrated flood hazard and risk assessment within QGIS.": "ارزیابی یکپارچه مخاطره و ریسک سیلاب در محیط QGIS.",
    "Publications": "آثار منتشرشده",
    "Recent Publications": "تازه‌ترین آثار منتشرشده",
    "Afshin Fouladi | Flood Risk Research & WebGIS": "افشین فولادی | پژوهش در زمینه ریسک سیلاب و وب‌جی‌آی‌اس",
    "Explore my research on flood risk, water resources engineering and disaster resilience, including publications, research projects and the SIAVASH–FARHAD WebGIS.": "با پژوهش‌های من در زمینه ریسک سیلاب، مهندسی منابع آب و تاب‌آوری در برابر سوانح، آثار منتشرشده، پروژه‌ها و سامانه وب‌جی‌آی‌اس سیاوش و فرهاد آشنا شوید.",
    "Afshin Fouladi presenting at the 2023 Floodplain Management Australia National Conference in Sydney.": "ارائه افشین فولادی در کنفرانس ملی مدیریت سیلاب‌دشت استرالیا در سیدنی در سال ۲۰۲۳.",
    "I publish as Afshin Fouladi Semnan.": "آثار علمی من با نام افشین فولادی سمنان منتشر می‌شوند.",
    "Read paper ↗": "مطالعه مقاله ↗",
    "All publications": "همه آثار منتشرشده",
    "More publications on ORCID": "آثار بیشتر در ORCID",
    "View Google Scholar profile": "مشاهده پروفایل گوگل اسکالر",
    "All publications | Afshin Fouladi": "همه آثار منتشرشده | افشین فولادی",
    "Publications by Afshin Fouladi Semnan, from the public ORCID record.": "فهرست آثار افشین فولادی سمنان بر اساس پروفایل عمومی ORCID.",
    "Publications listed on": "آثار ثبت‌شده در",
    "Afshin Fouladi Semnan’s ORCID profile": "پروفایل ORCID افشین فولادی سمنان",
    "View publication ↗": "مشاهده اثر ↗",
    "Contact": "تماس",
    "I welcome enquiries about research collaboration in flood risk, water resources engineering and disaster resilience.": "از پیشنهادهای همکاری پژوهشی در زمینه ریسک سیلاب، مهندسی منابع آب و تاب‌آوری در برابر سوانح استقبال می‌کنم.",
    "Afshin Fouladi · Melbourne, Australia": "افشین فولادی · ملبورن، استرالیا",
}


class PersianPage(HTMLParser):
    def __init__(self, english_path):
        super().__init__()
        self.canonical = f"https://afshinfs.github.io/fa{english_path}"
        self.english_path = english_path
        self.parts = []
        self.in_papers = False
        self.in_bibliography = False
        self.in_style = False

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        classes = (attrs.get("class") or "").split()
        if tag == "html":
            attrs.update(lang="fa", dir="rtl")
        if tag == "link" and attrs.get("rel") == "canonical":
            attrs["href"] = self.canonical
        if tag == "img" and attrs.get("src", "").startswith("assets/"):
            attrs["src"] = "/" + attrs["src"]
        if "language-switch" in classes:
            attrs.update(href=self.english_path, lang="en", hreflang="en")
        if tag == "ul" and "papers" in classes:
            self.in_papers = True
        if self.in_papers and tag in {"h2", "h3", "p"}:
            self.in_bibliography = True
        if self.in_papers and tag in {"h2", "h3"}:
            attrs.pop("dir", None)
        if (self.in_papers and tag == "li") or attrs.get("href", "").startswith("mailto:"):
            attrs["dir"] = "auto"
        if self.in_papers and "paper-link" in classes:
            attrs["dir"] = "rtl"
        for name in ("alt", "aria-label"):
            if name in attrs:
                if self.in_papers and name == "aria-label" and "paper-link" in classes:
                    attrs[name] = "مطالعهٔ " + attrs[name].removeprefix("Read ")
                else:
                    attrs[name] = FA.get(attrs[name], attrs[name])
        if attrs.get("property") == "og:url":
            attrs["content"] = self.canonical
        if attrs.get("property") == "og:locale":
            attrs["content"] = "fa_IR"
        if attrs.get("name") == "description" or attrs.get("property", "").startswith("og:"):
            attrs["content"] = FA.get(attrs["content"], attrs["content"])
        if tag == "style":
            self.in_style = True
        attr_html = "".join(
            f" {key}" if value is None else f' {key}="{escape(value, quote=True)}"'
            for key, value in attrs.items()
        )
        self.parts.append(f"<{tag}{attr_html}>")

    def handle_endtag(self, tag):
        if tag == "ul":
            self.in_papers = False
        if tag in {"h2", "h3", "p"}:
            self.in_bibliography = False
        if tag == "style":
            self.in_style = False
        self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        if self.in_style:
            self.parts.append(data)
            return
        content = data.strip()
        if not self.in_bibliography and content in FA:
            data = data.replace(content, FA[content], 1)
        self.parts.append(escape(data, quote=False))

    def handle_decl(self, declaration):
        self.parts.append(f"<!{declaration}>")


def build_persian_pages(site_dir):
    for section in ("", "publications/"):
        source = site_dir / section / "index.html"
        page = PersianPage("/" + section)
        page.feed(source.read_text(encoding="utf-8"))
        page.close()
        target = site_dir / "fa" / section / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("".join(page.parts), encoding="utf-8")
