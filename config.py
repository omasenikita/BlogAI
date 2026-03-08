# ─────────────────────────────────────────────
# config.py  —  BlogAI Settings & Constants
# ─────────────────────────────────────────────
# Change any value here to update the whole app.
# ─────────────────────────────────────────────

# ── Model ─────────────────────────────────────
MODEL_ID       = "meta-llama/Llama-3.1-8B-Instruct"
MAX_TOKENS     = 3000
TEMPERATURE    = 0.85
BATCH_SIZE     = 5     # blogs per "Load More" click
MAX_SEEN_AVOID = 15    # past titles sent to AI to avoid repeats

# ── Blog type styles ──────────────────────────
# Format: "Type": (text_color, background, stripe_color)
TYPE_STYLES = {
    "Tutorial":         ("#0EA5E9", "rgba(14,165,233,0.12)",  "#0EA5E9"),
    "Deep Dive":        ("#8B5CF6", "rgba(139,92,246,0.12)",  "#8B5CF6"),
    "Career Advice":    ("#C8922A", "rgba(200,146,42,0.15)",  "#C8922A"),
    "Project Showcase": ("#22C55E", "rgba(34,197,94,0.12)",   "#22C55E"),
    "Trend & News":     ("#EF4444", "rgba(239,68,68,0.12)",   "#EF4444"),
    "Opinion":          ("#EC4899", "rgba(236,72,153,0.12)",  "#EC4899"),
}

# ── Platform search URLs ──────────────────────
SEARCH_URLS = {
    "Medium":               "https://medium.com/search?q={}",
    "Dev.to":               "https://dev.to/search?q={}",
    "Hashnode":             "https://hashnode.com/search?q={}",
    "freeCodeCamp":         "https://www.freecodecamp.org/news/search/?query={}",
    "Towards Data Science": "https://towardsdatascience.com/search?q={}",
    "CSS-Tricks":           "https://css-tricks.com/?s={}",
}

# ── Sidebar dropdown options ──────────────────
INTEREST_OPTIONS = [
    "Artificial Intelligence", "Machine Learning",  "Web Development",
    "Data Science",            "Python",            "JavaScript",
    "DevOps & Cloud",          "Cybersecurity",     "Mobile Development",
    "Deep Learning",           "System Design",     "Career & Productivity",
    "Open Source",             "Blockchain & Web3", "UI/UX Design",
    "Database Engineering",
]

PROFESSION_OPTIONS = [
    "Student",
    "Employee",
    "Researcher",
    "Freelancer",
    "Job Seeker / Unemployed",
    "Entrepreneur",
    "Career Switcher",
    "Other",
]

READING_LEVEL_OPTIONS = [
    "Beginner",
    "Intermediate",
    "Advanced",
    "All Levels",
]

# ── Defaults ──────────────────────────────────
DEFAULT_INTERESTS   = ["Artificial Intelligence", "Python", "Machine Learning"]
DEFAULT_PROFESSION  = "Student"
DEFAULT_LEVEL_INDEX = 3   # "All Levels"