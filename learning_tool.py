#!/usr/bin/env python3
"""
AI/ML Learning Terminal Tool
A styled command-line interface to browse, inspect, and clone the top 16 AI/ML learning repositories.
Replicates the visual design of a retro terminal table.
"""

import sys
import os
import json
import time
import re
import subprocess
import webbrowser
from typing import Dict, List, Optional, Any

# Standard Library Imports first, then Third Party Imports
try:
    from colorama import init, Fore, Style
except ImportError:
    print("Error: colorama package is required. Install it using: pip install colorama")
    sys.exit(1)

try:
    import requests
except ImportError:
    print("Error: requests package is required. Install it using: pip install requests")
    sys.exit(1)

# Initialize colorama
init(autoreset=True)

# ─── Configuration & Registry ──────────────────────────────────────────────────
CACHE_FILE = ".repo_cache.json"
CACHE_TTL = 3600  # 1 Hour

REPOSITORIES = [
    {
        "id": 1,
        "repo_path": "microsoft/ML-For-Beginners",
        "baseline_stars": 84300,
        "short_desc": "A 12-week, 26-lesson curriculum about Machine Learning from Microsoft.",
        "tech_stack": ["Python", "Scikit-Learn", "Jupyter Notebooks"],
        "syllabus": [
            "Lesson 1-5: Introduction to ML & Data Preprocessing",
            "Lesson 6-10: Regression (Linear, Logistic, Polynomial)",
            "Lesson 11-15: Classification & Clustering Models",
            "Lesson 16-20: NLP & Text Classification",
            "Lesson 21-26: Time Series Forecasting & Reinforcement Learning"
        ],
        "hands_on_project": "Build a pumpkin price predictor and a recipe cuisine classifier."
    },
    {
        "id": 2,
        "repo_path": "Avik-Jain/100-Days-Of-ML-Code",
        "baseline_stars": 49800,
        "short_desc": "Avik Jain's daily curriculum with cheat sheets, code, and tutorials.",
        "tech_stack": ["Python", "Numpy", "Pandas", "Scikit-Learn"],
        "syllabus": [
            "Day 1-10: Data Preprocessing & Simple Linear Regression",
            "Day 11-25: Multiple Regression, Logistic Regression & KNN",
            "Day 26-50: SVM, Decision Trees, and Random Forests",
            "Day 51-75: K-Means, Hierarchical Clustering, and Apriori",
            "Day 76-100: Deep Learning basics & Neural Networks"
        ],
        "hands_on_project": "Visual infographic cheat sheets explaining algorithm mechanics in simple terms."
    },
    {
        "id": 3,
        "repo_path": "TheAlgorithms/Python",
        "baseline_stars": 219000,
        "short_desc": "Open-source implementations of all major algorithms in Python.",
        "tech_stack": ["Python", "Standard Library", "Math Modules"],
        "syllabus": [
            "Section 1: Basic Data Structures (Stacks, Queues, Trees, Graphs)",
            "Section 2: Sorting and Searching Algorithms",
            "Section 3: Dynamic Programming & Divide and Conquer",
            "Section 4: Custom Machine Learning algorithms written from scratch"
        ],
        "hands_on_project": "Understand the exact math behind linear regression, KNN, and decision trees by writing them natively."
    },
    {
        "id": 4,
        "repo_path": "mml-book/mml-book.github.io",
        "baseline_stars": 15100,
        "short_desc": "The companion code and notebooks for the 'Mathematics for Machine Learning' textbook.",
        "tech_stack": ["Python", "Numpy", "Matplotlib", "Sympy"],
        "syllabus": [
            "Part 1: Mathematical Foundations (Linear Algebra, Vector Calculus, Decompositions)",
            "Part 2: Probability and Distributions",
            "Part 3: Model Math (Linear Regression, PCA, Support Vector Machines)"
        ],
        "hands_on_project": "Execute vector projections, matrix factorization, and SVM decision boundaries in Jupyter notebooks."
    },
    {
        "id": 5,
        "repo_path": "GokuMohandas/Made-With-ML",
        "baseline_stars": 46700,
        "short_desc": "Complete production MLOps course teaching how to design, build, and deploy ML models.",
        "tech_stack": ["Python", "PyTorch", "Ray", "MLflow", "Docker", "GitHub Actions"],
        "syllabus": [
            "Module 1: Machine Learning Systems Design",
            "Module 2: Data Engineering, Labeling & Validation (Great Expectations)",
            "Module 3: Model Training, Hyperparameter Tuning & Tracking (MLflow)",
            "Module 4: Model Packaging (Docker), Scaling (Ray) & Deploying (FastAPI)",
            "Module 5: CI/CD Pipelines & Continuous Monitoring"
        ],
        "hands_on_project": "Deploy an end-to-end classification system complete with automated testing and drift monitoring."
    },
    {
        "id": 6,
        "repo_path": "labmlai/annotated_deep_learning_paper_implementations",
        "baseline_stars": 65900,
        "short_desc": "PyTorch implementations of deep learning papers side-by-side with code comments.",
        "tech_stack": ["Python", "PyTorch", "Transformers", "Diffusion Models"],
        "syllabus": [
            "Module 1: Transformers (Vanilla, Feedback, XL, Switch, RoPE, LoRA)",
            "Module 2: Diffusion Models (DDPM, DDIM, Stable Diffusion architecture)",
            "Module 3: Generative Adversarial Networks (GAN, CycleGAN, StyleGAN2)",
            "Module 4: Reinforcement Learning (PPO, DQN, Rainbow, SAC)"
        ],
        "hands_on_project": "Read code line-by-line corresponding to formulas in major AI papers (like attention mechanism or diffusion steps)."
    },
    {
        "id": 7,
        "repo_path": "karpathy/nn-zero-to-hero",
        "baseline_stars": 20800,
        "short_desc": "Andrej Karpathy's video course and notebook guides for building neural networks from scratch.",
        "tech_stack": ["Python", "PyTorch", "Graphviz (micrograd)"],
        "syllabus": [
            "Lesson 1: micrograd (Backpropagation engine from scratch)",
            "Lesson 2: makemore (Bigram, MLP, RNN, GRU, and Transformers)",
            "Lesson 3: Batch Normalization, Activations, and Optimization diagnostics",
            "Lesson 4: Replicating the GPT-2 paper from scratch (nanoGPT)"
        ],
        "hands_on_project": "Code a tiny autograd engine that does backpropagation over computational graphs, then train a character-level GPT."
    },
    {
        "id": 8,
        "repo_path": "HandsOnLLM/Hands-On-Large-Language-Models",
        "baseline_stars": 23400,
        "short_desc": "A practical course to train, fine-tune, deploy, and evaluate LLMs.",
        "tech_stack": ["Python", "Transformers", "Peft (LoRA)", "LangChain", "Vector DBs"],
        "syllabus": [
            "Module 1: LLM Foundations & Tokenization",
            "Module 2: Prompt Engineering & Retrieval-Augmented Generation (RAG)",
            "Module 3: Fine-Tuning LLMs (QLoRA, Instruction Tuning, DPO)",
            "Module 4: Quantization, Server Deployment, and Evaluation"
        ],
        "hands_on_project": "Fine-tune a Llama model on custom dataset instructions using QLoRA and evaluate the output alignment."
    },
    {
        "id": 9,
        "repo_path": "dair-ai/Prompt-Engineering-Guide",
        "baseline_stars": 71500,
        "short_desc": "A comprehensive guide on prompt engineering techniques and research.",
        "tech_stack": ["Prompt Engineering", "LLM APIs", "System Prompts"],
        "syllabus": [
            "Section 1: Prompting Basics (Zero-shot, Few-shot, Chain-of-Thought)",
            "Section 2: Advanced Prompting (ReAct, Self-Consistency, Active Prompt)",
            "Section 3: Prompt Security (Jailbreaking, Prompt Injection defense)",
            "Section 4: Prompting for specific tasks (Coding, QA, Reasoning)"
        ],
        "hands_on_project": "Design robust system instructions for agents that resist prompt injection attacks."
    },
    {
        "id": 10,
        "repo_path": "microsoft/ai-agents-for-beginners",
        "baseline_stars": 53900,
        "short_desc": "Microsoft's 12-lesson course to learn the fundamentals of building AI agents.",
        "tech_stack": ["Python", "Semantic Kernel", "AutoGen", "Azure AI"],
        "syllabus": [
            "Lesson 1-3: What is an Agent? Agent design patterns",
            "Lesson 4-6: Agent Tooling, Web Search, and Function Calling",
            "Lesson 7-9: Multi-Agent Orchestration & Conversation Loops",
            "Lesson 10-12: Testing, Evaluating, and Guardrails for Agents"
        ],
        "hands_on_project": "Build a multi-agent coding team where one agent writes python code and the other reviews/tests it."
    },
    {
        "id": 11,
        "repo_path": "NirDiamant/GenAI_Agents",
        "baseline_stars": 20500,
        "short_desc": "Notebook library demonstrating standard and advanced AI agent design patterns.",
        "tech_stack": ["Python", "LangChain", "CrewAI", "LangGraph"],
        "syllabus": [
            "Section 1: Single ReAct Agents and Router Agents",
            "Section 2: Memory-based Agents (Long-term, Episodic memory)",
            "Section 3: Plan-and-Execute Agents and Self-Correction architectures",
            "Section 4: Multi-Agent Orchestration and hierarchical teams"
        ],
        "hands_on_project": "Run structured notebooks showcasing LangGraph-based agents that can search the web and self-correct on failures."
    },
    {
        "id": 12,
        "repo_path": "NirDiamant/RAG_Techniques",
        "baseline_stars": 25900,
        "short_desc": "A comprehensive collection of advanced RAG (Retrieval-Augmented Generation) patterns.",
        "tech_stack": ["Python", "LlamaIndex", "LangChain", "ChromaDB"],
        "syllabus": [
            "Technique 1-10: Query Expansion, Reranking, Metadata Filtering",
            "Technique 11-20: Contextual Compression, Parent-Child chunking, Hybrid Search",
            "Technique 21-30: Sub-Query Decomposition, Self-RAG, Agentic RAG models"
        ],
        "hands_on_project": "Inspect visual pipelines and implement reranking search techniques using SentenceTransformers."
    },
    {
        "id": 13,
        "repo_path": "academic/awesome-datascience",
        "baseline_stars": 28600,
        "short_desc": "A curated list of data science resources, courses, and toolkits.",
        "tech_stack": ["Data Science Roadmap", "Tutorials", "Tools catalog"],
        "syllabus": [
            "Section 1: Data Science Foundations (Math, Stats, Coding)",
            "Section 2: Toolkits (Pandas, Numpy, Jupyter, R)",
            "Section 3: Machine Learning resources & courses",
            "Section 4: Interview prep & career guides"
        ],
        "hands_on_project": "Explore the structured learning path to select courses and toolkits for data science."
    },
    {
        "id": 14,
        "repo_path": "keon/awesome-nlp",
        "baseline_stars": 18200,
        "short_desc": "A curated list of natural language processing libraries, models, and datasets.",
        "tech_stack": ["NLP Resources", "Models", "Frameworks"],
        "syllabus": [
            "Section 1: NLP Toolkits (NLTK, SpaCy, HuggingFace, Gensim)",
            "Section 2: Core NLP tasks (Tokenization, POS tagging, NER, Translation)",
            "Section 3: Pretrained Language Models (BERT, GPT, RoBERTa)",
            "Section 4: Dataset catalogs and research papers"
        ],
        "hands_on_project": "Access a complete index of models and tools for processing, translating, and analyzing text."
    },
    {
        "id": 15,
        "repo_path": "aikorea/awesome-rl",
        "baseline_stars": 9600,
        "short_desc": "A curated roadmap and collection of reinforcement learning resources.",
        "tech_stack": ["RL Roadmap", "Courses", "Textbooks", "Code"],
        "syllabus": [
            "Section 1: Key Lectures (David Silver RL course, UC Berkeley RL)",
            "Section 2: Core Textbooks (Sutton & Barto RL Introduction)",
            "Section 3: Environment catalogs (Gymnasium, MuJoCo, Atari)",
            "Section 4: Frameworks (Stable-Baselines3, Ray RLLib)"
        ],
        "hands_on_project": "Select a curriculum to master Q-Learning, Deep Q-Networks (DQN), and Actor-Critic models."
    },
    {
        "id": 16,
        "repo_path": "FareedKhan-dev/all-rl-algorithms",
        "baseline_stars": 1400,
        "short_desc": "Implementations of popular reinforcement learning algorithms from scratch.",
        "tech_stack": ["Python", "Numpy", "Gymnasium"],
        "syllabus": [
            "Algorithm 1: Q-Learning & SARSA (Value-based methods)",
            "Algorithm 2: DQN (Deep Q-Network with replay buffer)",
            "Algorithm 3: Policy Gradient (REINFORCE)",
            "Algorithm 4: Actor-Critic (A2C / DDPG)"
        ],
        "hands_on_project": "Run simple, minimal-boilerplate Python files to watch agents learn to navigate maze grids and balance poles."
    }
]
# ─── Disk Cache Manager ────────────────────────────────────────────────────────
class CacheManager:
    @staticmethod
    def load_cache() -> Dict[str, Any]:
        if not os.path.exists(CACHE_FILE):
            return {}
        try:
            with open(CACHE_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return {}

    @staticmethod
    def save_cache(cache_data: Dict[str, Any]) -> None:
        try:
            with open(CACHE_FILE, "w") as f:
                json.dump(cache_data, f, indent=2)
        except Exception as e:
            pass

    @classmethod
    def get(cls, repo_path: str) -> Optional[Dict[str, Any]]:
        cache_data = cls.load_cache()
        entry = cache_data.get(repo_path)
        if entry:
            # Check if cache expired
            if time.time() - entry.get("timestamp", 0) < CACHE_TTL:
                return entry.get("data")
        return None

    @classmethod
    def set(cls, repo_path: str, data: Dict[str, Any]) -> None:
        cache_data = cls.load_cache()
        cache_data[repo_path] = {
            "timestamp": time.time(),
            "data": data
        }
        cls.save_cache(cache_data)

# ─── GitHub API Client Strategy ──────────────────────────────────────────────────
class GitHubClient:
    @staticmethod
    def _fetch_via_gh_cli(repo_path: str) -> Optional[Dict[str, Any]]:
        """Attempt to fetch repo details using authenticated GitHub CLI (gh)."""
        try:
            # Run 'gh api repos/owner/repo' which utilizes active keyring credentials
            cmd = ["gh", "api", f"repos/{repo_path}"]
            # Explicitly enforce utf-8 encoding to avoid Windows cp1252 decoder errors on unicode emojis/quotes
            result = subprocess.run(cmd, capture_output=True, encoding="utf-8", check=True)
            data = json.loads(result.stdout)
            return {
                "stars": data.get("stargazers_count", 0),
                "forks": data.get("forks_count", 0),
                "open_issues": data.get("open_issues_count", 0),
                "last_pushed": data.get("pushed_at", "N/A"),
                "live_description": data.get("description", ""),
                "default_branch": data.get("default_branch", "main")
            }
        except Exception:
            return None

    @staticmethod
    def _fetch_via_requests(repo_path: str) -> Optional[Dict[str, Any]]:
        """Attempt to fetch repo details via unauthenticated HTTPS requests."""
        try:
            url = f"https://api.github.com/repos/{repo_path}"
            # 5-second timeout to prevent hanging the CLI
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                return {
                    "stars": data.get("stargazers_count", 0),
                    "forks": data.get("forks_count", 0),
                    "open_issues": data.get("open_issues_count", 0),
                    "last_pushed": data.get("pushed_at", "N/A"),
                    "live_description": data.get("description", ""),
                    "default_branch": data.get("default_branch", "main")
                }
            return None
        except Exception:
            return None

    @classmethod
    def get_stats(cls, repo_path: str, force_refresh: bool = False) -> Dict[str, Any]:
        """Fetch statistics using caching, gh CLI, and HTTPS fallback strategies."""
        if not force_refresh:
            cached_data = CacheManager.get(repo_path)
            if cached_data:
                # Defensive check for existing cache files without 'source' or 'default_branch' key
                if "source" not in cached_data:
                    cached_data["source"] = "GitHub API (Cached)"
                if "default_branch" not in cached_data:
                    cached_data["default_branch"] = "main"
                return cached_data

        # Strategy 1: GitHub CLI (Authenticated, avoids rate limit)
        stats = cls._fetch_via_gh_cli(repo_path)
        
        # Strategy 2: requests HTTPS (Anonymous HTTP lookup)
        if not stats:
            stats = cls._fetch_via_requests(repo_path)

        # Strategy 3: local registry fallback (offline mode)
        if stats:
            stats["source"] = "GitHub API"
            CacheManager.set(repo_path, stats)
            return stats
        else:
            # Match baseline stars from repository registry
            baseline = next((r for r in REPOSITORIES if r["repo_path"] == repo_path), None)
            stars = baseline["baseline_stars"] if baseline else 0
            return {
                "stars": stars,
                "forks": "N/A",
                "open_issues": "N/A",
                "last_pushed": "N/A",
                "live_description": baseline["short_desc"] if baseline else "",
                "default_branch": "main",
                "source": "Offline Catalog"
            }

    @staticmethod
    def fetch_remote_tree(repo_path: str, default_branch: str) -> Optional[List[str]]:
        """Fetch remote file list recursively from GitHub API."""
        # Try GitHub CLI first (uses authentication, avoids rate limits)
        try:
            cmd = ["gh", "api", f"repos/{repo_path}/git/trees/{default_branch}?recursive=1"]
            result = subprocess.run(cmd, capture_output=True, encoding="utf-8", check=True)
            data = json.loads(result.stdout)
            tree = data.get("tree", [])
            return [item["path"] for item in tree if item.get("type") == "blob" and item.get("path", "").endswith(".md")]
        except Exception:
            pass

        # Try unauthenticated requests
        try:
            url = f"https://api.github.com/repos/{repo_path}/git/trees/{default_branch}?recursive=1"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                tree = data.get("tree", [])
                return [item["path"] for item in tree if item.get("type") == "blob" and item.get("path", "").endswith(".md")]
            return None
        except Exception:
            return None

    @staticmethod
    def fetch_raw_file(repo_path: str, default_branch: str, file_path: str) -> Optional[str]:
        """Fetch raw file content from raw.githubusercontent.com."""
        try:
            url = f"https://raw.githubusercontent.com/{repo_path}/{default_branch}/{file_path}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return response.text
            return None
        except Exception:
            return None

# ─── Terminal Presentation (View) ───────────────────────────────────────────────
class TUI:
    @staticmethod
    def clear_screen() -> None:
        """Clears terminal screen cross-platform."""
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def draw_header() -> None:
        """Draws retro terminal header matching image 1782148514734.jpg."""
        width = 70
        print(Fore.WHITE + Style.BRIGHT + "=" * width)
        print(Fore.WHITE + Style.BRIGHT + "                     TOP AI/ML LEARNING REPOSITORIES")
        print(Fore.WHITE + Style.BRIGHT + "=" * width)
        print()

    @classmethod
    def draw_list(cls, filtered_repos: List[Dict[str, Any]], search_query: Optional[str] = None) -> None:
        """Renders repositories list table formatted exactly as the image."""
        cls.clear_screen()
        cls.draw_header()
        
        if search_query:
            print(Fore.CYAN + f"Active Search Filter: '{search_query}' (Showing {len(filtered_repos)} matches)")
            print()

        # Print visual column headers
        print("   #  Repository                                                Stars")
        print("---  --------------------------------------------------------  ------")

        for repo in filtered_repos:
            idx = repo["id"]
            path = repo["repo_path"]
            
            # Fetch stars (uses cache by default for instant rendering)
            stats = GitHubClient.get_stats(path)
            stars = stats["stars"]
            
            # Format star values with commas (e.g., 84,300)
            if isinstance(stars, int):
                stars_str = f"{stars:,}"
            else:
                stars_str = str(stars)

            # Styled console colors matching terminal look
            idx_color = Fore.LIGHTBLACK_EX
            repo_color = Fore.WHITE
            stars_color = Fore.YELLOW + Style.BRIGHT

            # Replicate visual row formatting
            print(f"{idx_color}{idx:>3}{Style.RESET_ALL}  {repo_color}{path:<56}{Style.RESET_ALL}  {stars_color}{stars_str:>6}{Style.RESET_ALL}")
        
        print()
        print(Fore.WHITE + Style.BRIGHT + "-" * 70)

    @classmethod
    def draw_detail(cls, repo: Dict[str, Any], stats: Dict[str, Any], refresh_msg: str = "") -> None:
        """Draws detailed repository panel with syllabus and interactive action card."""
        cls.clear_screen()
        width = 70
        print(Fore.WHITE + Style.BRIGHT + "=" * width)
        print(Fore.GREEN + Style.BRIGHT + f" REPOSITORY DETAIL: {repo['repo_path']}")
        print(Fore.WHITE + Style.BRIGHT + "=" * width)
        
        if refresh_msg:
            print(Fore.CYAN + refresh_msg)
            print()

        # Description & Tech Stack
        desc = stats.get("live_description") or repo["short_desc"]
        print(Fore.WHITE + Style.BRIGHT + "Description:")
        print(Fore.LIGHTWHITE_EX + f" {desc}")
        print()

        tech_str = ", ".join(repo["tech_stack"])
        print(Fore.WHITE + Style.BRIGHT + "Tech Stack:")
        print(Fore.CYAN + f" {tech_str}")
        print()

        # Learning Syllabus
        print(Fore.WHITE + Style.BRIGHT + "Learning Syllabus:")
        for lesson in repo["syllabus"]:
            print(Fore.LIGHTWHITE_EX + f"  - {lesson}")
        print()

        # Practical Build Project
        print(Fore.WHITE + Style.BRIGHT + "Hands-on Project Goal:")
        print(Fore.GREEN + f"  {repo['hands_on_project']}")
        print()

        # GitHub statistics
        source_color = Fore.GREEN if stats["source"] == "GitHub API" else Fore.RED
        print(Fore.WHITE + Style.BRIGHT + f"Live GitHub Stats (Source: {source_color}{stats['source']}{Fore.WHITE}):")
        
        stars_val = stats["stars"]
        stars_formatted = f"{stars_val:,}" if isinstance(stars_val, int) else stars_val
        forks_val = stats["forks"]
        forks_formatted = f"{forks_val:,}" if isinstance(forks_val, int) else forks_val

        print(f"  - Stars:       {Fore.YELLOW}{stars_formatted}")
        print(f"  - Forks:       {Fore.YELLOW}{forks_formatted}")
        print(f"  - Open Issues: {Fore.YELLOW}{stats['open_issues']}")
        print(f"  - Last Pushed: {Fore.YELLOW}{stats['last_pushed']}")
        print()

        # Actions Card
        print(Fore.WHITE + Style.BRIGHT + "-" * width)
        print(Fore.LIGHTCYAN_EX + " [1] Open in Web Browser")
        print(Fore.LIGHTCYAN_EX + " [2] Clone Repository Locally")
        print(Fore.LIGHTCYAN_EX + " [3] Refresh Live Stats (Force API)")
        print(Fore.LIGHTCYAN_EX + " [4] Back to Main Repository List")
        
        # Check if cloned locally to display dynamic status for option 5
        workspace_base = r"C:\Users\deept"
        repo_name = repo["repo_path"].split("/")[-1]
        dest_dir = os.path.join(workspace_base, repo_name)
        if os.path.exists(dest_dir):
            print(Fore.GREEN + " [5] Read Lessons/READMEs (Local Files available!)")
        else:
            print(Fore.LIGHTCYAN_EX + " [5] Read Lessons/READMEs (Online Stream available!)")
            
        print(Fore.WHITE + Style.BRIGHT + "=" * width)

# ─── Operations Handler (Controller) ──────────────────────────────────────────
class Controller:
    @staticmethod
    def open_browser(repo_path: str) -> None:
        """Launch web browser pointing to target repository."""
        url = f"https://github.com/{repo_path}"
        print(Fore.CYAN + f"Launching system browser: {url}...")
        webbrowser.open(url)
        time.sleep(1)

    @staticmethod
    def clone_repo(repo_path: str) -> None:
        """Safely clones repository into user workspace folder."""
        # Sanitize path to defend against command injection
        if not re.match(r"^[a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+$", repo_path):
            print(Fore.RED + "Error: Invalid repository path syntax.")
            return

        # Setup destination directory within workspace
        workspace_base = r"C:\Users\deept"
        repo_name = repo_path.split("/")[-1]
        dest_dir = os.path.join(workspace_base, repo_name)

        print()
        print(Fore.WHITE + f"Preparing to clone {repo_path} to:")
        print(Fore.CYAN + f"  {dest_dir}")
        print()
        
        confirm = input(Fore.WHITE + "Confirm clone? [y/N]: ").strip().lower()
        if confirm != "y":
            print(Fore.YELLOW + "Cloning canceled.")
            return

        if os.path.exists(dest_dir):
            print(Fore.RED + f"Error: Target directory already exists: {dest_dir}")
            input("\nPress Enter to return...")
            return

        print(Fore.CYAN + f"Running: git clone https://github.com/{repo_path}.git...")
        try:
            cmd = ["git", "clone", f"https://github.com/{repo_path}.git", dest_dir]
            subprocess.run(cmd, check=True)
            print(Fore.GREEN + "\nSUCCESS: Repository cloned successfully!")
        except Exception as e:
            print(Fore.RED + f"\nError running git clone: {e}")
        
        input("\nPress Enter to return...")

    @classmethod
    def show_repo_details(cls, repo: Dict[str, Any]) -> None:
        """Controls detail view state machine."""
        force_api = False
        refresh_msg = ""
        while True:
            stats = GitHubClient.get_stats(repo["repo_path"], force_refresh=force_api)
            TUI.draw_detail(repo, stats, refresh_msg)
            force_api = False
            refresh_msg = ""

            choice = input(Fore.WHITE + "Select option [1-5]: ").strip()
            if choice == "1":
                cls.open_browser(repo["repo_path"])
            elif choice == "2":
                cls.clone_repo(repo["repo_path"])
            elif choice == "3":
                force_api = True
                refresh_msg = "Live stats refreshed from GitHub API!"
            elif choice == "4":
                break
            elif choice == "5":
                workspace_base = r"C:\Users\deept"
                repo_name = repo["repo_path"].split("/")[-1]
                dest_dir = os.path.join(workspace_base, repo_name)
                is_local = os.path.exists(dest_dir)
                cls.start_lesson_reader(
                    repo["repo_path"], 
                    dest_dir if is_local else None, 
                    is_local=is_local, 
                    default_branch=stats.get("default_branch", "main")
                )
            else:
                refresh_msg = "Invalid selection. Please enter a number 1-5."

    @classmethod
    def start_lesson_reader(cls, repo_path: str, dest_dir: Optional[str], is_local: bool, default_branch: str) -> None:
        """Browse and read local or remote markdown files within the repository."""
        md_files = []

        if is_local and dest_dir:
            print(Fore.CYAN + "\nScanning local directory for markdown files...")
            # Find all markdown files recursively
            for root, dirs, files in os.walk(dest_dir):
                dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
                for file in files:
                    if file.endswith('.md'):
                        full_path = os.path.join(root, file)
                        rel_path = os.path.relpath(full_path, dest_dir)
                        md_files.append((rel_path, full_path))
            md_files.sort(key=lambda x: x[0].lower())
        else:
            print(Fore.CYAN + "\nFetching remote repository file tree from GitHub API...")
            remote_files = GitHubClient.fetch_remote_tree(repo_path, default_branch)
            if not remote_files:
                print(Fore.RED + "\nFailed to fetch the remote repository structure. Check your internet connection.")
                input("\nPress Enter to return...")
                return
            md_files = [(path, path) for path in remote_files]

        if not md_files:
            print(Fore.RED + "\nNo markdown (.md) files found in this repository.")
            input("\nPress Enter to return...")
            return

        current_page = 0
        page_size = 15

        while True:
            TUI.clear_screen()
            width = 70
            print(Fore.WHITE + Style.BRIGHT + "=" * width)
            mode_str = "LOCAL FILES" if is_local else "REMOTE STREAM"
            print(Fore.GREEN + Style.BRIGHT + f" BROWSE LESSONS ({mode_str}): {repo_path}")
            print(Fore.WHITE + Style.BRIGHT + "=" * width)
            print(Fore.LIGHTWHITE_EX + f"Found {len(md_files)} markdown documents.")
            print()

            # Paginate files list
            start_idx = current_page * page_size
            end_idx = min(start_idx + page_size, len(md_files))
            
            for i in range(start_idx, end_idx):
                rel_path, _ = md_files[i]
                print(f"  {Fore.CYAN}[{i + 1}]{Style.RESET_ALL} {rel_path}")

            print()
            total_pages = (len(md_files) - 1) // page_size + 1
            print(Fore.LIGHTBLACK_EX + f"Page {current_page + 1} of {total_pages} (Items {start_idx + 1}-{end_idx} of {len(md_files)})")
            print(Fore.WHITE + Style.BRIGHT + "-" * width)
            print(Fore.LIGHTCYAN_EX + "  Actions: [n] Next Page, [p] Prev Page, [b] Back to Repo Details")
            print(Fore.WHITE + Style.BRIGHT + "=" * width)

            choice = input(Fore.WHITE + "Select file index or action: ").strip().lower()

            if choice == 'b':
                break
            elif choice == 'n':
                if end_idx < len(md_files):
                    current_page += 1
            elif choice == 'p':
                if current_page > 0:
                    current_page -= 1
            elif choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(md_files):
                    rel_path, path_identifier = md_files[idx]
                    cls.view_markdown_file(
                        rel_path, 
                        path_identifier, 
                        is_local=is_local, 
                        repo_path=repo_path, 
                        default_branch=default_branch
                    )
                else:
                    print(Fore.RED + "Invalid index number.")
                    time.sleep(1)

    @staticmethod
    def view_markdown_file(rel_path: str, path_identifier: str, is_local: bool, repo_path: str = "", default_branch: str = "main") -> None:
        """Render a local or remote markdown file page-by-page with basic syntax highlighting."""
        lines = []
        if is_local:
            try:
                with open(path_identifier, "r", encoding="utf-8") as f:
                    lines = f.readlines()
            except Exception as e:
                print(Fore.RED + f"Error reading file: {e}")
                input("\nPress Enter to return...")
                return
        else:
            print(Fore.CYAN + f"\nStreaming raw content for: {rel_path}...")
            content = GitHubClient.fetch_raw_file(repo_path, default_branch, path_identifier)
            if content is None:
                print(Fore.RED + "Error: Failed to fetch the file contents from GitHub.")
                input("\nPress Enter to return...")
                return
            lines = content.splitlines(keepends=True)

        line_idx = 0
        lines_per_page = 22

        while line_idx < len(lines):
            TUI.clear_screen()
            width = 70
            print(Fore.WHITE + Style.BRIGHT + "=" * width)
            mode_str = "LOCAL" if is_local else "REMOTE"
            print(Fore.GREEN + Style.BRIGHT + f" READING ({mode_str}): {rel_path}")
            print(Fore.WHITE + Style.BRIGHT + "=" * width)

            # Print page lines
            end_line = min(line_idx + lines_per_page, len(lines))
            for i in range(line_idx, end_line):
                line = lines[i].rstrip('\n')
                
                # Simple markdown rendering with terminal colors
                if line.startswith('###### '):
                    print(Fore.CYAN + Style.BRIGHT + line)
                elif line.startswith('##### '):
                    print(Fore.CYAN + Style.BRIGHT + line)
                elif line.startswith('#### '):
                    print(Fore.CYAN + Style.BRIGHT + line)
                elif line.startswith('### '):
                    print(Fore.CYAN + Style.BRIGHT + line)
                elif line.startswith('## '):
                    print(Fore.CYAN + Style.BRIGHT + line)
                elif line.startswith('# '):
                    print(Fore.CYAN + Style.BRIGHT + line)
                elif line.strip().startswith('- ') or line.strip().startswith('* '):
                    bullet_match = re.match(r"^(\s*)([-*]\s+)(.*)$", line)
                    if bullet_match:
                        indent, bullet, rest = bullet_match.groups()
                        print(indent + Fore.GREEN + bullet + Fore.WHITE + rest)
                    else:
                        print(line)
                elif line.strip().startswith('```'):
                    print(Fore.YELLOW + line)
                else:
                    print(line)

            print()
            print(Fore.WHITE + Style.BRIGHT + "-" * width)
            print(Fore.LIGHTBLACK_EX + f"Showing lines {line_idx + 1}-{end_line} of {len(lines)}")
            
            prompt = Fore.WHITE + f"Press {Fore.GREEN}[Enter]{Fore.WHITE} for next page, or {Fore.RED}'q'{Fore.WHITE} to stop reading: "
            choice = input(prompt).strip().lower()
            
            if choice == 'q':
                break
            
            line_idx = end_line
        
        if line_idx >= len(lines):
            input(Fore.GREEN + "\nEnd of document. Press Enter to return...")

    @classmethod
    def start_loop(cls) -> None:
        """Controls main application menu loop."""
        search_query = None
        
        # Capture graceful shutdowns
        try:
            while True:
                # Filter repositories if search query is present
                if search_query:
                    q = search_query.lower()
                    filtered = [
                        r for r in REPOSITORIES
                        if q in r["repo_path"].lower() 
                        or q in r["short_desc"].lower()
                        or any(q in tech.lower() for tech in r["tech_stack"])
                    ]
                else:
                    filtered = REPOSITORIES

                TUI.draw_list(filtered, search_query)

                prompt = Fore.WHITE + Style.BRIGHT + "Enter repository number [1-16] (or 's' to search, 'c' to clear, 'q' to quit): "
                user_input = input(prompt).strip().lower()

                if user_input == "q":
                    print(Fore.GREEN + "Exiting. Happy learning!")
                    break
                elif user_input == "s":
                    q = input(Fore.WHITE + "Enter search query (keywords, stack, name): ").strip()
                    search_query = q if q else None
                elif user_input == "c":
                    search_query = None
                elif user_input.isdigit():
                    idx = int(user_input)
                    selected_repo = next((r for r in REPOSITORIES if r["id"] == idx), None)
                    if selected_repo:
                        cls.show_repo_details(selected_repo)
                    else:
                        print(Fore.RED + f"Error: Repository index {idx} not found.")
                        time.sleep(1.5)
                else:
                    print(Fore.RED + "Error: Invalid command selection.")
                    time.sleep(1.2)
        except KeyboardInterrupt:
            # Restore terminal standard properties
            print(Fore.GREEN + "\n\nExiting application. Happy learning!")
            sys.exit(0)

# ─── Main Process Entry ────────────────────────────────────────────────────────
if __name__ == "__main__":
    Controller.start_loop()
