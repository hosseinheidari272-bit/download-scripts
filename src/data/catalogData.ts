export interface VideoCatalogItem {
  id: string;
  phaseOrSection: string;
  category: 'roadmap' | 'ms_genai';
  globalIndex: number;
  title: string;
  urlOrQuery: string;
  isSearchQuery: boolean;
  persianTitle: string;
  keyTopics: string[];
}

export interface GitRepoItem {
  id: string;
  name: string;
  url: string;
  descriptionFa: string;
}

export interface DirectFileItem {
  name: string;
  category: 'installer' | 'book' | 'vsix' | 'dataset' | 'gguf';
  url: string;
  targetDirKey: string;
  sizeEstimate: string;
  skipInMode4: boolean;
  skipBecauseVsCodeInstalled?: boolean;
}

export interface BugfixItem {
  id: number;
  title: string;
  errorSignature: string;
  problem: string;
  solution: string;
  codeSnippet: string;
}

export const PROJECT_PATHS: Record<string, string> = {
  BASE_DIR: String.raw`D:\ai_project`,
  ARCHIVE_FILE: String.raw`D:\ai_project\downloaded_ai_archive.txt`,
  CHECKPOINT_FILE: String.raw`D:\ai_project\pipeline_checkpoint.json`,
  TEST_MANIFEST_FILE: String.raw`D:\ai_project\test_mode_manifest.json`,
  ARIA2C_EXE: String.raw`D:\ai_project\aria2c.exe`,
  PHONE_LINKS_FILE: String.raw`D:\ai_project\PHONE_DIRECT_DOWNLOAD_LINKS.txt`,
  COOKIE_FILE: String.raw`D:\ai_project\cookies.txt`,
  CHROME_PROFILE_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\ai_studio_chrome_profile`,
  ROADMAP_DIR: String.raw`D:\ai_project\1_Master_AI_Roadmap`,
  MS_GENAI_DIR: String.raw`D:\ai_project\2_Microsoft_GenAI_21_Lessons`,
  VAULT_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault`,
  WHEELS_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\01_python_wheels`,
  REPOS_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\02_git_repositories`,
  INSTALLERS_DIR: String.raw`D:\ai_project\03_software_installers`,
  VAULT_INSTALLERS_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\03_software_installers`,
  VSIX_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\04_vscode_extensions`,
  BOOKS_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\05_books_and_docs`,
  BOOKS_TARJOME_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\05_books_and_docs\tarjome`,
  DATASETS_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\06_offline_datasets`,
  MODELS_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\07_pretrained_models_and_gguf`,
  MEMORY_FILE: String.raw`D:\ai_project\00_Offline_Survival_Vault\subflow_persistent_translation_memory.json`,
  ADB_DIR: String.raw`D:\ai_project\00_Offline_Survival_Vault\03_software_installers\platform-tools`,
};

export const API_KEYS: string[] = [
  'AQ.Ab8RN6Iirv167VCVtvVvnfK7081HQ87QDsZjm8D9aj6-npqXnA',
  'AQ.Ab8RN6JP5Mpwnm5BQFL3kxjc9BF8ZSy0fNW_pD1PREQBUqVQLw',
  'AQ.Ab8RN6I2zCdHmjog_HVl5RY9EEgBCoS_QphrPp1vtsfsB4OUGw',
];

export const TRANSLATION_MODELS: string[] = [
  'gemini-3.5-flash',
  'gemini-3.5-flash-lite',
  'gemini-3.1-pro',
  'gemini-2.5-flash',
  'gemini-2.5-flash-lite',
  'gemma-3-27b-it',
];

export const SUPERVISOR_MODELS: string[] = [
  'argon',
  'Argon 4',
  'gemini-3.1-pro',
  'gemini-2.5-pro',
  'gemini-3.8-flash',
];

export const AI_STUDIO_URLS = {
  translatorWindow: 'https://aistudio.google.com/prompts/new_chat?model=gemini-3.5-flash',
  codeDoctorWindow: 'https://aistudio.google.com/prompts/new_chat?model=argon',
};

export const EDGE_TTS_CONFIG = {
  voice: 'fa-IR-FaridNeural',
  sampleRate: 24000,
  channels: 1,
  sampleWidthBytes: 2,
  outputPattern: 'video_XX_dubbed_fa.wav',
};

export const COURSES_CATALOG: VideoCatalogItem[] = [
  // Phase 01: Python for AI (4 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_01_Python_for_AI',
    category: 'roadmap',
    globalIndex: 1,
    title: 'Harvard CS50 Introduction to Programming with Python Full Course',
    urlOrQuery: 'https://www.youtube.com/watch?v=nLRL_NcnK-4',
    isSearchQuery: false,
    persianTitle: 'دوره کامل مبانی برنامه‌نویسی پایتون دانشگاه هاروارد (CS50P)',
    keyTopics: ['Functions & Variables', 'Conditionals & Loops', 'Exceptions', 'Unit Tests', 'File I/O', 'Regex', 'OOP'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_01_Python_for_AI',
    category: 'roadmap',
    globalIndex: 2,
    title: 'Object Oriented Programming with Python Full Course for Beginners',
    urlOrQuery: 'https://www.youtube.com/watch?v=Ej_02ICOIgs',
    isSearchQuery: false,
    persianTitle: 'آموزش جامع برنامه‌نویسی شیءگرا (OOP) در پایتون',
    keyTopics: ['Classes & Instances', 'Inheritance', 'Encapsulation', 'Polymorphism', 'Class & Static Methods', 'Magic Dunder Methods'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_01_Python_for_AI',
    category: 'roadmap',
    globalIndex: 3,
    title: 'AsyncIO in Python Full Tutorial ArjanCodes',
    urlOrQuery: 'https://www.youtube.com/watch?v=t5Bo1Je9EmE',
    isSearchQuery: false,
    persianTitle: 'آموزش کامل برنامه‌نویسی ناهمگام (AsyncIO) در پایتون برای پایپلاین‌های هوش مصنوعی',
    keyTopics: ['Event Loop', 'Coroutines', 'Tasks & Futures', 'asyncio.gather', 'Non-blocking I/O', 'Concurrent API Calls'],
  },
  {
    id: 'video_04',
    phaseOrSection: 'Phase_01_Python_for_AI',
    category: 'roadmap',
    globalIndex: 4,
    title: 'Pydantic Tutorial Python Data Validation ArjanCodes',
    urlOrQuery: 'https://www.youtube.com/watch?v=Vj-iU-8_xLs',
    isSearchQuery: false,
    persianTitle: 'اعتبارسنجی داده‌ها و خروجی‌های ساختاریافته LLM با کتابخانه Pydantic',
    keyTopics: ['BaseModel', 'Field Validators', 'JSON Schema', 'Type Hints', 'Structured LLM Outputs', 'Serialization'],
  },

  // Phase 02: Math for ML (5 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_02_Math_for_ML',
    category: 'roadmap',
    globalIndex: 5,
    title: '3Blue1Brown Essence of Linear Algebra Vectors',
    urlOrQuery: 'https://www.youtube.com/watch?v=fNk_zzaMoSs',
    isSearchQuery: false,
    persianTitle: 'مفهوم شهودی جبر خطی و بردارها (3Blue1Brown)',
    keyTopics: ['Vectors', 'Vector Addition', 'Scalar Multiplication', 'Coordinate Systems', 'Vector Spaces'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_02_Math_for_ML',
    category: 'roadmap',
    globalIndex: 6,
    title: '3Blue1Brown Linear transformations and matrices',
    urlOrQuery: 'https://www.youtube.com/watch?v=kYB8IZa5AuE',
    isSearchQuery: false,
    persianTitle: 'تبدیل‌های خطی و ماتریس‌ها در فضای برداری',
    keyTopics: ['Linear Transformations', 'Basis Vectors', 'Matrix-Vector Multiplication', 'Shear & Rotation', 'Feature Projections'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_02_Math_for_ML',
    category: 'roadmap',
    globalIndex: 7,
    title: '3Blue1Brown Essence of Calculus Derivative',
    urlOrQuery: 'https://www.youtube.com/watch?v=WUvTyaaNkzM',
    isSearchQuery: false,
    persianTitle: 'ماهیت حساب دیفرانسیل و مفهوم مشتق برای بهینه‌سازی',
    keyTopics: ['Limits', 'Instantaneous Rate of Change', 'Derivatives', 'Chain Rule', 'Slope & Sensitivity'],
  },
  {
    id: 'video_04',
    phaseOrSection: 'Phase_02_Math_for_ML',
    category: 'roadmap',
    globalIndex: 8,
    title: '3Blue1Brown Neural Networks and Backpropagation Calculus',
    urlOrQuery: 'https://www.youtube.com/watch?v=aircAruvnKk',
    isSearchQuery: false,
    persianTitle: 'ساختار شبکه‌های عصبی و ریاضیات پس‌انتشار خطا (Backpropagation)',
    keyTopics: ['Multilayer Perceptrons', 'Activations', 'Weights & Biases', 'Cost Function', 'Gradient Descent', 'Backpropagation'],
  },
  {
    id: 'video_05',
    phaseOrSection: 'Phase_02_Math_for_ML',
    category: 'roadmap',
    globalIndex: 9,
    title: 'StatQuest Statistics Fundamentals Josh Starmer',
    urlOrQuery: 'https://www.youtube.com/watch?v=qBigTkBLU6g',
    isSearchQuery: false,
    persianTitle: 'مبانی آمار و احتمالات کاربردی در یادگیری ماشین (StatQuest)',
    keyTopics: ['Distributions', 'Variance & Standard Deviation', 'p-values', 'Maximum Likelihood', 'Hypothesis Testing'],
  },

  // Phase 03: Data Stack (3 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_03_Data_Stack',
    category: 'roadmap',
    globalIndex: 10,
    title: 'Data Analysis with Python Course freeCodeCamp',
    urlOrQuery: 'https://www.youtube.com/watch?v=r-uOLxNrNk8',
    isSearchQuery: false,
    persianTitle: 'دوره جامع تحلیل داده با پایتون (freeCodeCamp)',
    keyTopics: ['Exploratory Data Analysis', 'Data Cleaning', 'Jupyter Notebooks', 'Visualization', 'Statistical Summaries'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_03_Data_Stack',
    category: 'roadmap',
    globalIndex: 11,
    title: 'Complete Python Pandas Data Science Tutorial Keith Galli',
    urlOrQuery: 'https://www.youtube.com/watch?v=vmEHCJofslg',
    isSearchQuery: false,
    persianTitle: 'آموزش عملی کتابخانه Pandas برای علم داده',
    keyTopics: ['DataFrames', 'Groupby & Aggregations', 'Filtering & Indexing', 'Missing Data', 'CSV & Parquet Processing'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_03_Data_Stack',
    category: 'roadmap',
    globalIndex: 12,
    title: 'Python NumPy Tutorial for Beginners Keith Galli',
    urlOrQuery: 'https://www.youtube.com/watch?v=QUT1VHiLmmI',
    isSearchQuery: false,
    persianTitle: 'محاسبات آرایه‌ای و برداری سریع با کتابخانه NumPy',
    keyTopics: ['ndarrays', 'Broadcasting', 'Vectorized Operations', 'Slicing & Reshaping', 'Linear Algebra in NumPy'],
  },

  // Phase 04: Classical ML (4 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_04_Classical_ML',
    category: 'roadmap',
    globalIndex: 13,
    title: 'Stanford CS229 Machine Learning Andrew Ng Lecture 1',
    urlOrQuery: 'https://www.youtube.com/watch?v=jGwO_UgTS7I',
    isSearchQuery: false,
    persianTitle: 'یادگیری ماشین دانشگاه استنفورد (CS229) با تدریس اندرو ان‌جی',
    keyTopics: ['Supervised Learning', 'Unsupervised Learning', 'Linear Regression', 'Gradient Descent', 'Logistic Regression'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_04_Classical_ML',
    category: 'roadmap',
    globalIndex: 14,
    title: 'Machine Learning with Python and Scikit-Learn Full Course freeCodeCamp',
    urlOrQuery: 'https://www.youtube.com/watch?v=hDKCxebp88A',
    isSearchQuery: false,
    persianTitle: 'دوره کامل پیاده‌سازی یادگیری ماشین با Scikit-Learn',
    keyTopics: ['Train/Validation/Test Split', 'Feature Engineering', 'Cross-Validation', 'Hyperparameter Tuning', 'Pipelines'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_04_Classical_ML',
    category: 'roadmap',
    globalIndex: 15,
    title: 'XGBoost Part 1 Regression StatQuest',
    urlOrQuery: 'https://www.youtube.com/watch?v=OtD8wVaFm6E',
    isSearchQuery: false,
    persianTitle: 'کالبدشکافی الگوریتم قدرتمند XGBoost برای مسائل رگرسیون و داده‌های جدولی',
    keyTopics: ['Gradient Boosted Trees', 'Residuals', 'Similarity Score', 'Regularization Lambda', 'Tree Pruning'],
  },
  {
    id: 'video_04',
    phaseOrSection: 'Phase_04_Classical_ML',
    category: 'roadmap',
    globalIndex: 16,
    title: 'StatQuest Decision Trees and Random Forests',
    urlOrQuery: 'https://www.youtube.com/watch?v=J4Wdy0Wc_xQ',
    isSearchQuery: false,
    persianTitle: 'درخت‌های تصمیم و جنگل تصادفی (Random Forests) به زبان ساده',
    keyTopics: ['Gini Impurity', 'Information Gain', 'Bagging', 'Bootstrap Aggregation', 'Out-of-Bag Error'],
  },

  // Phase 05: Deep Learning PyTorch (3 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_05_Deep_Learning_PyTorch',
    category: 'roadmap',
    globalIndex: 17,
    title: 'PyTorch for Deep Learning Machine Learning Full Course Daniel Bourke',
    urlOrQuery: 'https://www.youtube.com/watch?v=V_xro1bcAuA',
    isSearchQuery: false,
    persianTitle: 'دوره جامع یادگیری عمیق با PyTorch از صفر تا صد (Daniel Bourke)',
    keyTopics: ['PyTorch Tensors', 'Autograd', 'nn.Module', 'Training & Evaluation Loops', 'CNN & Computer Vision', 'Transfer Learning'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_05_Deep_Learning_PyTorch',
    category: 'roadmap',
    globalIndex: 18,
    title: 'Deep Learning Specialization Andrew Ng Neural Networks',
    urlOrQuery: 'https://www.youtube.com/watch?v=CS4cs9xVecg',
    isSearchQuery: false,
    persianTitle: 'تخصص یادگیری عمیق اندرو ان‌جی: معماری شبکه‌های عصبی عمیق',
    keyTopics: ['Forward & Backward Propagation', 'Activation Functions', 'Weight Initialization', 'Adam & Momentum', 'Batch Normalization'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_05_Deep_Learning_PyTorch',
    category: 'roadmap',
    globalIndex: 19,
    title: 'Practical Deep Learning for Coders Lesson 1 Jeremy Howard fast.ai',
    urlOrQuery: 'https://www.youtube.com/watch?v=8SF_h3xF3cE',
    isSearchQuery: false,
    persianTitle: 'یادگیری عمیق عملی برای برنامه‌نویسان (fast.ai - جرمی هاوارد)',
    keyTopics: ['Top-Down Learning', 'Fine-Tuning Vision Models', 'DataBlock API', 'Learning Rate Finder', 'Deployment'],
  },

  // Phase 06: Transformers NLP Karpathy (7 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 20,
    title: 'Andrej Karpathy building micrograd neural networks',
    urlOrQuery: 'https://www.youtube.com/watch?v=VMj-3S1tku0',
    isSearchQuery: false,
    persianTitle: 'ساخت موتور مشتق‌گیری خودکار (Micrograd) از صفر با آندره کارپاتی',
    keyTopics: ['Computational Graphs', 'Scalar Autograd Engine', 'Backprop from Scratch', 'MLP in Pure Python'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 21,
    title: 'Andrej Karpathy building makemore language modeling',
    urlOrQuery: 'https://www.youtube.com/watch?v=PaCmpygFfXo',
    isSearchQuery: false,
    persianTitle: 'مدل‌سازی زبان در سطح کاراکتر (Makemore) با آندره کارپاتی',
    keyTopics: ['Bigram Language Models', 'Negative Log Likelihood', 'Multinomial Sampling', 'Embeddings'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 22,
    title: "Andrej Karpathy Let's build GPT from scratch in code spelled out",
    urlOrQuery: 'https://www.youtube.com/watch?v=kCc8FmEb1nY',
    isSearchQuery: false,
    persianTitle: 'ساخت مدل زبانی GPT از صفر مطلق در پایتون و پای‌تورچ (کارپاتی)',
    keyTopics: ['Self-Attention', 'Multi-Head Attention', 'Positional Encoding', 'Residual Connections', 'LayerNorm', 'Decoder Transformer'],
  },
  {
    id: 'video_04',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 23,
    title: "Andrej Karpathy Let's build the GPT Tokenizer",
    urlOrQuery: 'https://www.youtube.com/watch?v=zduSFxRajkE',
    isSearchQuery: false,
    persianTitle: 'ساخت توکنایزر GPT و الگوریتم BPE از صفر با آندره کارپاتی',
    keyTopics: ['Byte Pair Encoding (BPE)', 'UTF-8 Byte Streams', 'Regex Splitting', 'tiktoken', 'SentencePiece', 'Vocabulary Design'],
  },
  {
    id: 'video_05',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 24,
    title: "Andrej Karpathy Let's reproduce GPT-2 124M",
    urlOrQuery: 'https://www.youtube.com/watch?v=l8pRSuU81PU',
    isSearchQuery: false,
    persianTitle: 'بازتولید کامل مدل GPT-2 (۱۲۴ میلیون پارامتر) از صفر تا آموزش نهایی',
    keyTopics: ['FlashAttention', 'Mixed Precision (BF16/TF32)', 'torch.compile', 'Distributed Data Parallel (DDP)', 'Cosine LR Schedule'],
  },
  {
    id: 'video_06',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 25,
    title: 'Umar Jamil Attention is all you need Coding a Transformer in PyTorch',
    urlOrQuery: 'https://www.youtube.com/watch?v=bCz4OMemCcA',
    isSearchQuery: false,
    persianTitle: 'پیاده‌سازی خط‌به‌خط مقاله Attention Is All You Need در پای‌تورچ (عمر جمیل)',
    keyTopics: ['Encoder-Decoder Architecture', 'Scaled Dot-Product Attention', 'Cross-Attention', 'Causal Masking', 'Bilingual Translation'],
  },
  {
    id: 'video_07',
    phaseOrSection: 'Phase_06_Transformers_NLP_Karpathy',
    category: 'roadmap',
    globalIndex: 26,
    title: 'Umar Jamil LLaMA explained KV-Cache RoPE',
    urlOrQuery: 'https://www.youtube.com/watch?v=Mn_9W1nCFLo',
    isSearchQuery: false,
    persianTitle: 'کالبدشکافی معماری LLaMA: مکانیزم KV-Cache، RoPE و SwiGLU',
    keyTopics: ['Rotary Positional Embeddings (RoPE)', 'Grouped-Query Attention (GQA)', 'KV-Cache Inference', 'RMSNorm', 'SwiGLU'],
  },

  // Phase 07: LLMs RAG FineTuning (3 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_07_LLMs_RAG_FineTuning',
    category: 'roadmap',
    globalIndex: 27,
    title: 'Learn RAG From Scratch Python AI Tutorial LangChain freeCodeCamp',
    urlOrQuery: 'https://www.youtube.com/watch?v=sVcwVQRHIc8',
    isSearchQuery: false,
    persianTitle: 'آموزش جامع سیستم‌های RAG (تولید تقویت‌شده با بازیابی) از صفر در پایتون',
    keyTopics: ['Chunking Strategies', 'Vector Embeddings', 'ChromaDB & FAISS', 'Multi-Query Retrieval', 'RAG Fusion', 'Reranking'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_07_LLMs_RAG_FineTuning',
    category: 'roadmap',
    globalIndex: 28,
    title: 'Fine-Tuning Large Language Models LoRA QLoRA HuggingFace',
    urlOrQuery: 'https://www.youtube.com/watch?v=eC6Hd1hFvos',
    isSearchQuery: false,
    persianTitle: 'فاین‌تیونینگ مدل‌های زبانی بزرگ با روش‌های LoRA و QLoRA در HuggingFace',
    keyTopics: ['PEFT', '4-bit Quantization (NF4)', 'SFTTrainer', 'Instruction Tuning Datasets', 'Adapter Merging'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_07_LLMs_RAG_FineTuning',
    category: 'roadmap',
    globalIndex: 29,
    title: 'Umar Jamil LoRA Low-Rank Adaptation Explained',
    urlOrQuery: 'https://www.youtube.com/watch?v=PXWYUTMt-AU',
    isSearchQuery: false,
    persianTitle: 'کالبدشکافی ریاضی و کدنویسی LoRA (Low-Rank Adaptation) از صفر',
    keyTopics: ['Low-Rank Matrix Decomposition', 'Rank r and Alpha Scaling', 'Freezing Base Weights', 'VRAM Optimization'],
  },

  // Phase 08: AI Agents MultiAgent MCP (4 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_08_AI_Agents_MultiAgent_MCP',
    category: 'roadmap',
    globalIndex: 30,
    title: 'LangGraph Full Course Building Stateful AI Agents',
    urlOrQuery: 'ytsearch1:LangGraph Full Course Building AI Agents Python freeCodeCamp',
    isSearchQuery: true,
    persianTitle: 'دوره کامل ساخت ایجنت‌های هوشمند حالت‌دار (Stateful) با LangGraph',
    keyTopics: ['StateGraph', 'Nodes & Conditional Edges', 'Checkpointers & Memory', 'Human-in-the-Loop', 'Tool Calling'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_08_AI_Agents_MultiAgent_MCP',
    category: 'roadmap',
    globalIndex: 31,
    title: 'Multi AI Agent Systems with crewAI Full Course',
    urlOrQuery: 'ytsearch1:Multi AI Agent Systems with crewAI Full Course Joao Moura',
    isSearchQuery: true,
    persianTitle: 'طراحی سیستم‌های چندایجنتی (Multi-Agent) با چارچوب crewAI',
    keyTopics: ['Role-Playing Agents', 'Task Delegation', 'Sequential & Hierarchical Crews', 'Custom Tools', 'Structured Outputs'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_08_AI_Agents_MultiAgent_MCP',
    category: 'roadmap',
    globalIndex: 32,
    title: 'Building Local AI Agents with Ollama and Python',
    urlOrQuery: 'ytsearch1:Building Local AI Agents with Ollama Python Dave Ebbelaar',
    isSearchQuery: true,
    persianTitle: 'ساخت ایجنت‌های هوش مصنوعی کاملاً محلی و آفلاین با Ollama و پایتون',
    keyTopics: ['Local LLM Execution', 'GGUF Quantized Models', 'Local Function Calling', 'Offline RAG + Agent Loop'],
  },
  {
    id: 'video_04',
    phaseOrSection: 'Phase_08_AI_Agents_MultiAgent_MCP',
    category: 'roadmap',
    globalIndex: 33,
    title: 'Model Context Protocol MCP Server in Python',
    urlOrQuery: 'ytsearch1:Model Context Protocol MCP Full Tutorial Python Anthropic',
    isSearchQuery: true,
    persianTitle: 'آموزش کامل پروتکل استاندارد MCP (Model Context Protocol) و ساخت سرور پایتون',
    keyTopics: ['MCP Architecture', 'Resources, Prompts & Tools', 'Stdio & SSE Transports', 'FastMCP Python SDK'],
  },

  // Phase 09: Reasoning MLOps Production (3 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_09_Reasoning_MLOps_Production',
    category: 'roadmap',
    globalIndex: 34,
    title: 'DeepSeek-R1 Paper Explained GRPO Reasoning Models',
    urlOrQuery: 'ytsearch1:DeepSeek R1 Explained GRPO Reinforcement Learning Umar Jamil',
    isSearchQuery: true,
    persianTitle: 'تحلیل کامل مقاله DeepSeek-R1 و الگوریتم GRPO در مدل‌های استدلال‌گر',
    keyTopics: ['Group Relative Policy Optimization (GRPO)', 'Chain-of-Thought RL', 'Rule-Based Rewards', 'Model Distillation'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_09_Reasoning_MLOps_Production',
    category: 'roadmap',
    globalIndex: 35,
    title: 'MLOps Course Machine Learning Operations',
    urlOrQuery: 'ytsearch1:MLOps Course Machine Learning Operations freeCodeCamp',
    isSearchQuery: true,
    persianTitle: 'دوره جامع مهندسی عملیات یادگیری ماشین (MLOps) در محیط عملیاتی',
    keyTopics: ['Experiment Tracking', 'Model Registry', 'Data Drift Monitoring', 'CI/CD for ML', 'Containerization'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_09_Reasoning_MLOps_Production',
    category: 'roadmap',
    globalIndex: 36,
    title: 'Deploying AI Models with FastAPI and vLLM',
    urlOrQuery: 'ytsearch1:FastAPI Full Course for Machine Learning and AI Deployment',
    isSearchQuery: true,
    persianTitle: 'استقرار پرتوان مدل‌های هوش مصنوعی با FastAPI و موتور vLLM',
    keyTopics: ['Async FastAPI Endpoints', 'PagedAttention in vLLM', 'Continuous Batching', 'Streaming SSE Responses'],
  },

  // Phase 10: Multimodal VLMs, GPU/CUDA Kernels, RLHF/DPO, Quantization & AI Specialist Mastery (6 videos)
  {
    id: 'video_01',
    phaseOrSection: 'Phase_10_Multimodal_Kernels_Security_Specialist',
    category: 'roadmap',
    globalIndex: 58,
    title: 'Umar Jamil Coding a Vision Language Model VLM PaliGemma from scratch in PyTorch',
    urlOrQuery: 'https://www.youtube.com/watch?v=vVaRhZXovbw',
    isSearchQuery: false,
    persianTitle: 'پیاده‌سازی مدل چندوجهی بینایی-زبان (Multimodal VLM / PaliGemma) از صفر در پای‌تورچ (عمر جمیل)',
    keyTopics: ['SigLIP Vision Encoder', 'Cross-Modal Linear Projection', 'Image + Text Token Concatenation', 'KV-Cache in Multimodal LLMs'],
  },
  {
    id: 'video_02',
    phaseOrSection: 'Phase_10_Multimodal_Kernels_Security_Specialist',
    category: 'roadmap',
    globalIndex: 59,
    title: 'GPU Programming CUDA and Triton Kernels for Deep Learning FlashAttention',
    urlOrQuery: 'ytsearch1:Umar Jamil FlashAttention CUDA GPU Memory Hierarchy Explained',
    isSearchQuery: true,
    persianTitle: 'برنامه‌نویسی پردازنده گرافیکی (CUDA و Triton)، معماری حافظه SRAM/HBM و الگوریتم FlashAttention',
    keyTopics: ['GPU Memory Hierarchy (SRAM vs HBM)', 'Tiling & Online Softmax', 'Kernel Fusion in Triton', 'Custom PyTorch CUDA Extensions'],
  },
  {
    id: 'video_03',
    phaseOrSection: 'Phase_10_Multimodal_Kernels_Security_Specialist',
    category: 'roadmap',
    globalIndex: 60,
    title: 'RLHF PPO DPO and GRPO Alignment Coded From Scratch in PyTorch',
    urlOrQuery: 'ytsearch1:Umar Jamil Direct Preference Optimization DPO RLHF PPO Explained PyTorch',
    isSearchQuery: true,
    persianTitle: 'هم‌راستاسازی مدل‌های زبانی (RLHF, PPO, DPO, GRPO) و پیاده‌سازی ریاضی از صفر در پای‌تورچ',
    keyTopics: ['Reward Modeling (Bradley-Terry)', 'KL-Divergence Penalty', 'Direct Preference Optimization (DPO)', 'Group Relative Policy Optimization (GRPO)'],
  },
  {
    id: 'video_04',
    phaseOrSection: 'Phase_10_Multimodal_Kernels_Security_Specialist',
    category: 'roadmap',
    globalIndex: 61,
    title: 'Speech Recognition Whisper and Neural Audio TTS Architectures in PyTorch',
    urlOrQuery: 'ytsearch1:OpenAI Whisper Speech Recognition Architecture Explained PyTorch Audio AI',
    isSearchQuery: true,
    persianTitle: 'معماری مدل‌های صوتی و گفتاری (OpenAI Whisper، تشخیص گفتار ASR و سنتز عصبی صدا TTS)',
    keyTopics: ['Log-Mel Spectrograms', 'Encoder-Decoder Audio Transformers', 'Neural Audio Codecs (EnCodec/RVQ)', 'Zero-Shot Voice Cloning'],
  },
  {
    id: 'video_05',
    phaseOrSection: 'Phase_10_Multimodal_Kernels_Security_Specialist',
    category: 'roadmap',
    globalIndex: 62,
    title: 'LLM Quantization Internals FP16 BF16 INT8 NF4 GPTQ AWQ GGUF and Speculative Decoding',
    urlOrQuery: 'https://www.youtube.com/watch?v=0VdNflU08yA',
    isSearchQuery: false,
    persianTitle: 'کالبدشکافی عمیق کوانتیزه‌سازی مدل‌ها (INT8, NF4, GPTQ, AWQ, GGUF) و رمزگشایی حدسی (Speculative Decoding)',
    keyTopics: ['Symmetric vs Asymmetric Quantization', '4-bit NormalFloat (NF4) & Double Quantization', 'Activation-Aware Weight Quantization (AWQ)', 'Speculative Decoding Draft/Target Models'],
  },
  {
    id: 'video_06',
    phaseOrSection: 'Phase_10_Multimodal_Kernels_Security_Specialist',
    category: 'roadmap',
    globalIndex: 63,
    title: 'LLM Evaluation RAGAS Agentic Benchmarks Guardrails and AI Security Red Teaming',
    urlOrQuery: 'ytsearch1:Evaluating LLMs and RAG Pipelines RAGAS DeepEval AI Guardrails Full Tutorial',
    isSearchQuery: true,
    persianTitle: 'ارزیابی مهندسی سیستم‌های LLM و RAG (با RAGAS و LLM-as-a-Judge)، گاردریل‌ها و تست نفوذ هوش مصنوعی',
    keyTopics: ['Faithfulness & Context Precision (RAGAS)', 'LLM-as-a-Judge Rubrics', 'Prompt Injection Defense & Guardrails', 'Agent Trajectory Evaluation'],
  },

  // Part B: 2_Microsoft_GenAI_21_Lessons\Course_Lessons (21 videos)
  {
    id: 'video_01',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 37,
    title: 'Lesson 01 Introduction to Generative AI and LLMs Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 01 Introduction to Generative AI and LLMs',
    isSearchQuery: true,
    persianTitle: 'درس ۰۱ مایکروسافت: مقدمه‌ای بر هوش مصنوعی مولد و مدل‌های زبانی بزرگ',
    keyTopics: ['Generative AI Foundations', 'Transformer Evolution', 'Tokens & Embeddings', 'LLM Capabilities'],
  },
  {
    id: 'video_02',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 38,
    title: 'Lesson 02 Exploring and Comparing Different LLMs Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 02 Exploring and Comparing Different LLMs',
    isSearchQuery: true,
    persianTitle: 'درس ۰۲ مایکروسافت: بررسی، مقایسه و انتخاب مدل‌های مختلف LLM',
    keyTopics: ['Foundation vs Fine-Tuned Models', 'Open-Weights vs Proprietary', 'Benchmarks', 'Cost & Latency Tradeoffs'],
  },
  {
    id: 'video_03',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 39,
    title: 'Lesson 03 Using Generative AI Responsibly Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 03 Using Generative AI Responsibly',
    isSearchQuery: true,
    persianTitle: 'درس ۰۳ مایکروسافت: استفاده مسئولانه و ایمن از هوش مصنوعی مولد',
    keyTopics: ['Hallucinations', 'Bias Mitigation', 'Content Safety Filters', 'Red Teaming & Guardrails'],
  },
  {
    id: 'video_04',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 40,
    title: 'Lesson 04 Understanding Prompt Engineering Fundamentals Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 04 Understanding Prompt Engineering Fundamentals',
    isSearchQuery: true,
    persianTitle: 'درس ۰۴ مایکروسافت: اصول و مبانی مهندسی پرامپت',
    keyTopics: ['System vs User Prompts', 'Zero-Shot & Few-Shot', 'Instruction Formatting', 'Output Structuring'],
  },
  {
    id: 'video_05',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 41,
    title: 'Lesson 05 Creating Advanced Prompts Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 05 Creating Advanced Prompts',
    isSearchQuery: true,
    persianTitle: 'درس ۰۵ مایکروسافت: تکنیک‌های پیشرفته مهندسی پرامپت',
    keyTopics: ['Chain-of-Thought (CoT)', 'Self-Consistency', 'Tree of Thoughts', 'ReAct Prompting', 'Temperature & Top-p'],
  },
  {
    id: 'video_06',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 42,
    title: 'Lesson 06 Building Text Generation Applications Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 06 Building Text Generation Applications',
    isSearchQuery: true,
    persianTitle: 'درس ۰۶ مایکروسافت: ساخت اپلیکیشن‌های تولید متن با پایتون',
    keyTopics: ['SDK Integration', 'Streaming Completions', 'Token Counting', 'Prompt Templates'],
  },
  {
    id: 'video_07',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 43,
    title: 'Lesson 07 Building Chat Applications Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 07 Building Chat Applications',
    isSearchQuery: true,
    persianTitle: 'درس ۰۷ مایکروسافت: معماری و پیاده‌سازی اپلیکیشن‌های چت هوشمند',
    keyTopics: ['Multi-Turn Conversation History', 'Context Window Management', 'Sliding Window & Summarization Memory'],
  },
  {
    id: 'video_08',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 44,
    title: 'Lesson 08 Building Search Applications Vector Databases Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 08 Building Search Applications Vector Databases',
    isSearchQuery: true,
    persianTitle: 'درس ۰۸ مایکروسافت: ساخت موتورهای جستجوی معنایی و دیتابیس‌های برداری',
    keyTopics: ['Semantic vs Keyword Search', 'Cosine Similarity', 'Dot Product', 'HNSW Vector Indexing'],
  },
  {
    id: 'video_09',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 45,
    title: 'Lesson 09 Building Image Generation Applications Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 09 Building Image Generation Applications',
    isSearchQuery: true,
    persianTitle: 'درس ۰۹ مایکروسافت: ساخت برنامه‌های تولید و ویرایش تصویر با مدل‌های انتشاری',
    keyTopics: ['Diffusion Models', 'CLIP Conditioning', 'Negative Prompts', 'Inpainting & Outpainting'],
  },
  {
    id: 'video_10',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 46,
    title: 'Lesson 10 Building Low Code AI Applications Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 10 Building Low Code AI Applications',
    isSearchQuery: true,
    persianTitle: 'درس ۱۰ مایکروسافت: توسعه سریع برنامه‌های هوش مصنوعی Low-Code',
    keyTopics: ['Workflow Automation', 'Visual Orchestration', 'Rapid Prototyping'],
  },
  {
    id: 'video_11',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 47,
    title: 'Lesson 11 Integrating External Applications with Function Calling Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 11 Function Calling',
    isSearchQuery: true,
    persianTitle: 'درس ۱۱ مایکروسافت: اتصال به APIها و ابزارهای بیرونی با Function Calling',
    keyTopics: ['JSON Schema Tool Definitions', 'Tool Dispatch Loop', 'Structured Arguments', 'Error Recovery'],
  },
  {
    id: 'video_12',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 48,
    title: 'Lesson 12 Designing UX for AI Applications Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 12 Designing UX for AI Applications',
    isSearchQuery: true,
    persianTitle: 'درس ۱۲ مایکروسافت: اصول طراحی تجربه کاربری (UX) برای محصولات هوش مصنوعی',
    keyTopics: ['Streaming UI Patterns', 'Source Citations', 'Confidence Indicators', 'Human Feedback Loops'],
  },
  {
    id: 'video_13',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 49,
    title: 'Lesson 13 Securing Your Generative AI Applications Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 13 Securing Your Generative AI Applications',
    isSearchQuery: true,
    persianTitle: 'درس ۱۳ مایکروسافت: امنیت سایبری برنامه‌های هوش مصنوعی و مقابله با Prompt Injection',
    keyTopics: ['Direct & Indirect Prompt Injection', 'Jailbreak Defense', 'Least Privilege Tool Access', 'Data Sanitization'],
  },
  {
    id: 'video_14',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 50,
    title: 'Lesson 14 The Generative AI Application Lifecycle LLMOps Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 14 Generative AI Application Lifecycle LLMOps',
    isSearchQuery: true,
    persianTitle: 'درس ۱۴ مایکروسافت: چرخه حیات اپلیکیشن‌های هوش مصنوعی مولد (LLMOps)',
    keyTopics: ['Evaluation Metrics (Groundedness, Relevance)', 'Tracing & Observability', 'A/B Testing Prompts'],
  },
  {
    id: 'video_15',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 51,
    title: 'Lesson 15 Retrieval Augmented Generation RAG and Vector Databases Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 15 Retrieval Augmented Generation RAG',
    isSearchQuery: true,
    persianTitle: 'درس ۱۵ مایکروسافت: معماری پیشرفته RAG و پایگاه‌های داده برداری',
    keyTopics: ['Hybrid Search (BM25 + Dense)', 'Chunk Overlap Tuning', 'Citation Grounding', 'RAG Evaluation'],
  },
  {
    id: 'video_16',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 52,
    title: 'Lesson 16 Open Source Models and Hugging Face Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 16 Open Source Models and Hugging Face',
    isSearchQuery: true,
    persianTitle: 'درس ۱۶ مایکروسافت: کار با مدل‌های متن‌باز و اکوسیستم Hugging Face',
    keyTopics: ['transformers Pipeline', 'Model Cards & Licenses', 'safetensors', 'Quantization'],
  },
  {
    id: 'video_17',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 53,
    title: 'Lesson 17 AI Agents Frameworks and Architectures Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 17 AI Agents',
    isSearchQuery: true,
    persianTitle: 'درس ۱۷ مایکروسافت: معماری ایجنت‌های هوش مصنوعی و فریم‌ورک‌های برنامه‌ریزی',
    keyTopics: ['Perception-Planning-Action Loop', 'Short & Long-Term Agent Memory', 'Multi-Agent Collaboration'],
  },
  {
    id: 'video_18',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 54,
    title: 'Lesson 18 Fine-Tuning LLMs Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 18 Fine-Tuning LLMs',
    isSearchQuery: true,
    persianTitle: 'درس ۱۸ مایکروسافت: آموزش تکمیلی (Fine-Tuning) مدل‌های زبانی بزرگ',
    keyTopics: ['When to Fine-Tune vs RAG', 'JSONL Dataset Curation', 'LoRA / QLoRA', 'DPO Alignment'],
  },
  {
    id: 'video_19',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 55,
    title: 'Lesson 19 Building with Small Language Models SLMs Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 19 Building with Small Language Models',
    isSearchQuery: true,
    persianTitle: 'درس ۱۹ مایکروسافت: ساخت سیستم‌های بهینه با مدل‌های زبانی کوچک (SLM)',
    keyTopics: ['Phi-3 / Qwen / Gemma Architecture', 'On-Device Edge Inference', 'Knowledge Distillation'],
  },
  {
    id: 'video_20',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 56,
    title: 'Lesson 20 Building with Mistral Models Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 20 Building with Mistral Models',
    isSearchQuery: true,
    persianTitle: 'درس ۲۰ مایکروسافت: توسعه برنامه‌های هوشمند با خانواده مدل‌های Mistral و Mixtral',
    keyTopics: ['Sliding Window Attention', 'Sparse Mixture of Experts (SMoE)', 'Function Calling with Mistral'],
  },
  {
    id: 'video_21',
    phaseOrSection: '2_Microsoft_GenAI_21_Lessons\\Course_Lessons',
    category: 'ms_genai',
    globalIndex: 57,
    title: 'Lesson 21 Building with Meta Llama Models Microsoft',
    urlOrQuery: 'ytsearch1:Microsoft Generative AI for Beginners Lesson 21 Building with Meta Llama Models',
    isSearchQuery: true,
    persianTitle: 'درس ۲۱ مایکروسافت: ساخت اپلیکیشن‌های پیشرفته با خانواده مدل‌های Meta Llama 3',
    keyTopics: ['Llama 3.1 Architecture', '128K Context Length', 'Llama Guard Safety', 'Local GGUF Deployment'],
  },
];

export const GIT_REPOSITORIES: GitRepoItem[] = [
  {
    id: 'microsoft_generative_ai_21_lessons',
    name: 'microsoft_generative_ai_21_lessons',
    url: 'https://github.com/microsoft/generative-ai-for-beginners.git',
    descriptionFa: 'مخزن رسمی دوره ۲۱ درس هوش مصنوعی مولد مایکروسافت به همراه تمام نوت‌بوک‌ها و کدهای پایتون',
  },
  {
    id: 'microsoft_ai_for_beginners',
    name: 'microsoft_ai_for_beginners',
    url: 'https://github.com/microsoft/AI-For-Beginners.git',
    descriptionFa: 'برنامه درسی جامع ۱۲ هفته‌ای و ۲۴ درسی هوش مصنوعی مایکروسافت (شبکه‌های عصبی، بینایی ماشین، NLP)',
  },
  {
    id: 'microsoft_ml_for_beginners',
    name: 'microsoft_ml_for_beginners',
    url: 'https://github.com/microsoft/ML-For-Beginners.git',
    descriptionFa: 'دوره کامل یادگیری ماشین کلاسیک مایکروسافت با Scikit-Learn و پروژه‌های کاربردی',
  },
  {
    id: 'karpathy_nn_zero_to_hero',
    name: 'karpathy_nn_zero_to_hero',
    url: 'https://github.com/karpathy/nn-zero-to-hero.git',
    descriptionFa: 'نوت‌بوک‌ها و کدهای دوره Zero to Hero آندره کارپاتی',
  },
  {
    id: 'karpathy_nanoGPT',
    name: 'karpathy_nanoGPT',
    url: 'https://github.com/karpathy/nanoGPT.git',
    descriptionFa: 'سریع‌ترین و تمیزترین مخزن آموزش و فاین‌تیونینگ مدل‌های GPT با PyTorch',
  },
  {
    id: 'karpathy_micrograd',
    name: 'karpathy_micrograd',
    url: 'https://github.com/karpathy/micrograd.git',
    descriptionFa: 'موتور Autograd مینیاتوری آندره کارپاتی برای درک عمیق Backpropagation',
  },
  {
    id: 'pytorch_deep_learning_bourke',
    name: 'pytorch_deep_learning_bourke',
    url: 'https://github.com/mrdbourke/pytorch-deep-learning.git',
    descriptionFa: 'تمام کدها، کتاب الکترونیکی و تمرین‌های دوره جامع PyTorch دنیل بورک',
  },
  {
    id: 'handson_ml3_geron',
    name: 'handson_ml3_geron',
    url: 'https://github.com/ageron/handson-ml3.git',
    descriptionFa: 'نوت‌بوک‌های کامل ویرایش سوم کتاب معروف Hands-On Machine Learning اورلین ژرون',
  },
  {
    id: 'langchain_langgraph',
    name: 'langchain_langgraph',
    url: 'https://github.com/langchain-ai/langgraph.git',
    descriptionFa: 'سورس‌کد و مثال‌های ساخت ایجنت‌های چندگانه و حالت‌دار با LangGraph',
  },
  {
    id: 'crewai_examples',
    name: 'crewai_examples',
    url: 'https://github.com/crewAIInc/crewAI-examples.git',
    descriptionFa: 'مجموعه پروژه‌های واقعی سیستم‌های Multi-Agent با فریم‌ورک crewAI',
  },
  {
    id: 'deepseek_r1',
    name: 'deepseek_r1',
    url: 'https://github.com/deepseek-ai/DeepSeek-R1.git',
    descriptionFa: 'مخزن رسمی و مستندات فنی مدل استدلال‌گر DeepSeek-R1',
  },
  {
    id: 'vllm_project',
    name: 'vllm_project',
    url: 'https://github.com/vllm-project/vllm.git',
    descriptionFa: 'موتور استنتاج و سروینگ فوق‌سریع مدل‌های زبانی بزرگ (vLLM)',
  },
];

export const DIRECT_FILES_AND_INSTALLERS: DirectFileItem[] = [
  // Installers & ADB
  {
    name: 'platform-tools-latest-windows.zip',
    category: 'installer',
    url: 'https://dl.google.com/android/repository/platform-tools-latest-windows.zip',
    targetDirKey: 'INSTALLERS_DIR',
    sizeEstimate: '14 MB',
    skipInMode4: true,
  },
  {
    name: 'OllamaSetup.exe',
    category: 'installer',
    url: 'https://ollama.com/download/OllamaSetup.exe',
    targetDirKey: 'INSTALLERS_DIR',
    sizeEstimate: '740 MB',
    skipInMode4: true,
  },
  {
    name: 'python-3.11.9-amd64.exe',
    category: 'installer',
    url: 'https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe',
    targetDirKey: 'INSTALLERS_DIR',
    sizeEstimate: '25 MB',
    skipInMode4: true,
  },
  {
    name: 'Git-2.44.0-64-bit.exe',
    category: 'installer',
    url: 'https://github.com/git-for-windows/git/releases/download/v2.44.0.windows.1/Git-2.44.0-64-bit.exe',
    targetDirKey: 'INSTALLERS_DIR',
    sizeEstimate: '64 MB',
    skipInMode4: true,
  },
  {
    name: 'zeal-0.9.1-portable-windows-x64.zip',
    category: 'installer',
    url: 'https://github.com/zealdocs/zeal/releases/download/v0.9.1/zeal-0.9.1-portable-windows-x64.zip',
    targetDirKey: 'INSTALLERS_DIR',
    sizeEstimate: '38 MB',
    skipInMode4: true,
  },

  // Reference PDF Books
  {
    name: 'Mathematics_for_Machine_Learning_Official_Book.pdf',
    category: 'book',
    url: 'https://mml-book.github.io/book/mml-book.pdf',
    targetDirKey: 'BOOKS_DIR',
    sizeEstimate: '14 MB',
    skipInMode4: false,
  },
  {
    name: 'Deep_Learning_Ian_Goodfellow_Reference.pdf',
    category: 'book',
    url: 'https://raw.githubusercontent.com/janishar/mit-deep-learning-book-pdf/master/complete-book-pdf/deeplearningbook.pdf',
    targetDirKey: 'BOOKS_DIR',
    sizeEstimate: '16 MB',
    skipInMode4: false,
  },

  // VS Code Extensions (Defined in catalog, skipped automatically because VS Code is installed)
  {
    name: 'ms-python.python.vsix',
    category: 'vsix',
    url: 'https://marketplace.visualstudio.com/_apis/public/gallery/publishers/ms-python/vsextensions/python/latest/vspackage',
    targetDirKey: 'VSIX_DIR',
    sizeEstimate: '48 MB',
    skipInMode4: true,
    skipBecauseVsCodeInstalled: true,
  },
  {
    name: 'ms-toolsai.jupyter.vsix',
    category: 'vsix',
    url: 'https://marketplace.visualstudio.com/_apis/public/gallery/publishers/ms-toolsai/vsextensions/jupyter/latest/vspackage',
    targetDirKey: 'VSIX_DIR',
    sizeEstimate: '32 MB',
    skipInMode4: true,
    skipBecauseVsCodeInstalled: true,
  },
  {
    name: 'charliermarsh.ruff.vsix',
    category: 'vsix',
    url: 'https://marketplace.visualstudio.com/_apis/public/gallery/publishers/charliermarsh/vsextensions/ruff/latest/vspackage',
    targetDirKey: 'VSIX_DIR',
    sizeEstimate: '18 MB',
    skipInMode4: true,
    skipBecauseVsCodeInstalled: true,
  },
  {
    name: 'saoudrizwan.claude-dev-cline.vsix',
    category: 'vsix',
    url: 'https://marketplace.visualstudio.com/_apis/public/gallery/publishers/saoudrizwan/vsextensions/claude-dev/latest/vspackage',
    targetDirKey: 'VSIX_DIR',
    sizeEstimate: '22 MB',
    skipInMode4: true,
    skipBecauseVsCodeInstalled: true,
  },

  // Offline Datasets
  {
    name: 'california_housing.csv',
    category: 'dataset',
    url: 'https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv',
    targetDirKey: 'DATASETS_DIR',
    sizeEstimate: '1.4 MB',
    skipInMode4: false,
  },
  {
    name: 'iris_dataset.csv',
    category: 'dataset',
    url: 'https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv',
    targetDirKey: 'DATASETS_DIR',
    sizeEstimate: '4 KB',
    skipInMode4: false,
  },
  {
    name: 'tiny_shakespeare.txt',
    category: 'dataset',
    url: 'https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt',
    targetDirKey: 'DATASETS_DIR',
    sizeEstimate: '1.1 MB',
    skipInMode4: false,
  },
  {
    name: 'titanic_train.csv',
    category: 'dataset',
    url: 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv',
    targetDirKey: 'DATASETS_DIR',
    sizeEstimate: '60 KB',
    skipInMode4: false,
  },

  // Local GGUF Models
  {
    name: 'nomic-embed-text-v1.5.Q8_0.gguf',
    category: 'gguf',
    url: 'https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF/resolve/main/nomic-embed-text-v1.5.Q8_0.gguf',
    targetDirKey: 'MODELS_DIR',
    sizeEstimate: '146 MB',
    skipInMode4: true,
  },
  {
    name: 'Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf',
    category: 'gguf',
    url: 'https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf',
    targetDirKey: 'MODELS_DIR',
    sizeEstimate: '1.12 GB',
    skipInMode4: true,
  },
  {
    name: 'Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf',
    category: 'gguf',
    url: 'https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/resolve/main/qwen2.5-coder-7b-instruct-q4_k_m.gguf',
    targetDirKey: 'MODELS_DIR',
    sizeEstimate: '4.68 GB',
    skipInMode4: true,
  },
  {
    name: 'Llama-3.1-8B-Instruct-Q4_K_M.gguf',
    category: 'gguf',
    url: 'https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf',
    targetDirKey: 'MODELS_DIR',
    sizeEstimate: '4.92 GB',
    skipInMode4: true,
  },
  {
    name: 'DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf',
    category: 'gguf',
    url: 'https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF/resolve/main/DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf',
    targetDirKey: 'MODELS_DIR',
    sizeEstimate: '4.68 GB',
    skipInMode4: true,
  },
  {
    name: 'Spark-X2.6-4B-Q4_K_M.gguf',
    category: 'gguf',
    url: 'https://huggingface.co/bartowski/Spark-X2.6-4B-GGUF/resolve/main/Spark-X2.6-4B-Q4_K_M.gguf',
    targetDirKey: 'MODELS_DIR',
    sizeEstimate: '2.52 GB',
    skipInMode4: true,
  },
];

export const PRETRAINED_CACHED_MODELS = {
  torchvision: ['resnet50', 'efficientnet_b0'],
  huggingface: [
    'gpt2',
    'bert-base-uncased',
    't5-small',
    'sentence-transformers/all-MiniLM-L6-v2',
    'BAAI/bge-small-en-v1.5',
  ],
};

export const OFFLINE_PYTHON_PACKAGES: string[] = [
  'pip',
  'setuptools',
  'wheel',
  'virtualenv',
  'uv',
  'yt-dlp',
  'edge-tts',
  'imageio-ffmpeg',
  'pypdf',
  'pydantic',
  'rich',
  'typer',
  'pytest',
  'black',
  'ruff',
  'mypy',
  'requests',
  'httpx',
  'tqdm',
  'numpy',
  'scipy',
  'sympy',
  'pandas',
  'polars',
  'matplotlib',
  'seaborn',
  'jupyterlab',
  'ipywidgets',
  'scikit-learn',
  'xgboost',
  'lightgbm',
  'catboost',
  'optuna',
  'torch',
  'torchvision',
  'torchaudio',
  'opencv-python',
  'pillow',
  'transformers',
  'datasets',
  'evaluate',
  'accelerate',
  'tokenizers',
  'sentencepiece',
  'safetensors',
  'huggingface_hub',
  'peft',
  'trl',
  'chromadb',
  'faiss-cpu',
  'sentence-transformers',
  'langchain',
  'langchain-community',
  'langchain-core',
  'langgraph',
  'crewai',
  'crewai-tools',
  'autogen-agentchat',
  'mcp',
  'fastapi',
  'uvicorn',
  'gradio',
  'streamlit',
  'ollama',
  'google-genai',
];

export const ANDROID_AND_WINDOWS_NET_CONFIG = {
  jumpJumpVpnPackages: [
    'app.jumpjumpvpn.jumpjumpvpn',
    'com.jumpjumpvpn.app',
    'com.jumpjump.vpn',
    'app.jumpjump.vpn',
    'com.jump.vpn',
    'io.jumpjump.vpn',
    'com.vpn.jumpjump',
  ],
  psiphonPackages: [
    'com.psiphon3.subscription',
    'com.psiphon3',
    'com.psiphon3.browser',
    'com.psiphon3.pro',
  ],
  pdaNetPhonePackages: [
    'com.pdanet',
    'com.foxfi.pdanet',
    'com.junefabrics.pdanet',
  ],
  pdaNetPcExe: String.raw`C:\Program Files (x86)\PdaNet for Android\PdaNetPC.exe`,
  protonVpnExes: [
    String.raw`C:\Program Files\Proton\VPN\ProtonVPN.Launcher.exe`,
    String.raw`C:\Program Files\Proton\VPN\ProtonVPN.Client.exe`,
    String.raw`C:\Program Files\Proton\VPN\ProtonVPN.exe`,
  ],
};

export const BUGFIX_ANATOMY: BugfixItem[] = [
  {
    id: 1,
    title: 'رفع خطای نادیده گرفتن حالت اتصال دستی (گزینه ۲ شبکه)',
    errorSignature: 'skip_automated_network ignored in Heartbeat & ensure_network()',
    problem:
      'متغیر skip_automated_network در منوی شروع تغییر می‌کرد، اما داخل توابع شروع شبکه و مانیتورینگ پس‌زمینه ۲۰ ثانیه‌ای (Heartbeat) چک نمی‌شد و اسکریپت دوباره سراغ ۵ مرحله اتوماتیک ADB و VPN می‌رفت.',
    solution:
      'قرار دادن شرط بررسی if SKIP_AUTOMATED_NETWORK: در خط اول تمام توابع شبکه و حلقه مانیتورینگ ۲۰ ثانیه‌ای تا در حالت دستی، فقط پینگ بررسی شود و هیچ دستوری به ADB، PdaNet یا ProtonVPN ارسال نشود.',
    codeSnippet: `def ensure_internet_connection() -> bool:
    if SKIP_AUTOMATED_NETWORK:
        while not check_raw_internet_connectivity():
            log_warn("[حالت دستی] اینترنت قطع است. بدون دستکاری ADB/VPN منتظر اتصال شما...")
            time.sleep(5)
        return True
    return run_5_stage_smart_network_pipeline()`,
  },
  {
    id: 2,
    title: 'رفع کرش دوبله در الگوریتم WSOLA (IndexError: list index out of range)',
    errorSignature: 'IndexError: list index out of range in time_stretch_wsola_pcm16',
    problem:
      'در الگوریتم کشش زمانی صدا (time_stretch_wsola_pcm16)، در آخرین فریم صوتی، جمع شدن موقعیت خروجی با اندازه پنجره از طول کل آرایه صوتی رد می‌شد و برنامه کرش می‌کرد.',
    solution:
      'محدود کردن حلقه به out_pos + hop_out + win_size <= out_len و کنترل سقف ایندکس با تابع min() در تمام دسترسی‌های آرایه.',
    codeSnippet: `while out_pos + hop_out + win_size <= out_len and in_pos + win_size < in_len:
    best_offset = find_best_overlap_offset(samples, in_pos, prev_tail, win_size, search_range)
    actual_in = min(max(0, in_pos + best_offset), in_len - win_size)
    for i in range(win_size):
        target_idx = min(out_pos + i, out_len - 1)
        output[target_idx] += int(samples[actual_in + i] * window[i])`,
  },
  {
    id: 3,
    title: 'رفع خطای خروج کاذب در ارتقای دسترسی ادمین (SystemExit: 0)',
    errorSignature: 'SystemExit: 0 caught by except BaseException -> False Code Doctor Trigger',
    problem:
      'وقتی اسکریپت خودش را به حالت Run as Administrator ارتقا می‌داد، فرآیند قبلی را با sys.exit(0) می‌بست. چون در انتهای کد از except BaseException استفاده شده بود، خروج طبیعی برنامه به عنوان کرش تلقی می‌شد و بی‌مورد دکتر کد Argon 4 را فعال می‌کرد.',
    solution:
      'تغییر مدیریت خطای انتهای برنامه به except Exception as exc: تا خروج‌های سیستمی (SystemExit و KeyboardInterrupt) به طور طبیعی خارج شوند.',
    codeSnippet: `if __name__ == "__main__":
    try:
        elevate_to_admin_if_needed()
        main_interactive_Entrypoint()
    except (KeyboardInterrupt, SystemExit):
        raise
    except Exception as exc:
        invoke_argon4_code_doctor(exc, traceback.format_exc())`,
  },
  {
    id: 4,
    title: 'مدیریت تبلیغات ۱۰ ثانیه‌ای JumpJumpVPN و بستن پنجره Feedback کروم',
    errorSignature: 'Samsung Browser / Play Store Ad hijack & Chrome Error 520 Send Feedback focus',
    problem:
      'کلیک روی دکمه اتصال VPN گوشی باعث باز شدن تبلیغ ویدیویی و هدایت به مرورگر سامسونگ یا پلی‌استور می‌شد. همچنین در کروم، قطع لحظه‌ای اینترنت صفحه خطای ۵۲۰ و کادر Send Feedback را باز می‌کرد و اسکریپت متن را جای پرامپت در کادر فیدبک می‌نوشت.',
    solution:
      'افزودن مکث ۱۰ ثانیه‌ای برای اتمام تبلیغ گوشی + ارسال کلید KEYCODE_BACK برای بستن تبلیغ و مرورگر مزاحم، و ارسال کلید Escape در کروم قبل از تایپ پرامپت.',
    codeSnippet: `adb_shell("input tap 540 1180")  # Tap Connect in JumpJumpVPN
time.sleep(10.5)                 # Wait out 10-second video ad
adb_shell("input keyevent KEYCODE_BACK")
time.sleep(1.0)
adb_shell("input swipe 540 450 540 1350 400")  # Pull-to-refresh green check`,
  },
  {
    id: 5,
    title: 'رفع خطای قفل بودن دیتابیس کوکی کروم (Could not copy Chrome cookie database)',
    errorSignature: 'PermissionError: Could not copy Chrome cookie database',
    problem:
      'مرورگر کروم در ویندوز هنگام باز بودن، فایل کوکی‌های خود را به صورت انحصاری قفل می‌کند؛ بنابراین دستور مستقیم --cookies-from-browser chrome در yt-dlp با خطای دسترسی مواجه می‌شد.',
    solution:
      'اول بررسی وجود فایل D:\\ai_project\\cookies.txt (اولویت طلایی) و در صورت عدم وجود، کپی کردن فایل کوکی با فلگ اشتراکی ویندوز (FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE) به پوشه موقت.',
    codeSnippet: `if COOKIE_FILE.exists() and COOKIE_FILE.stat().st_size > 64:
    cmd.extend(["--cookies", str(COOKIE_FILE)])
else:
    unlocked_cookie_jar = export_chrome_cookies_shared_win32()
    if unlocked_cookie_jar:
        cmd.extend(["--cookies", str(unlocked_cookie_jar)])`,
  },
  {
    id: 6,
    title: 'رفع خطای aria2c exited with code 22 در دانلود ویدیوهای یوتیوب',
    errorSignature: 'ERROR: aria2c exited with code 22 (HTTP 403 Forbidden on googlevideo.com)',
    problem:
      'لینک‌های استریم یوتیوب (googlevideo.com) به هدرها و امضای کلاینت استخراج‌کننده حساس هستند. وقتی لینک به برنامه بیرونی aria2c با ۱۶ اتصال همزمان داده شد، سرور یوتیوب درخواست را رد کرد و کد خطای ۲۲ داد.',
    solution:
      'استفاده از aria2c فقط برای دانلود فایل‌های مستقیم (مدل‌ها، کتاب‌ها و ابزارها) و استفاده از دانلودر چندرشته‌ای داخلی خود yt-dlp (--concurrent-fragments 8) برای ویدیوهای یوتیوب.',
    codeSnippet: `# For YouTube videos: internal yt-dlp fragment downloader (NEVER aria2c)
yt_cmd.extend(["--concurrent-fragments", "8", "--retries", "15", "--fragment-retries", "15"])
# For Direct Files (GGUF, PDFs, Installers): use aria2c with 16 connections
aria_cmd = [str(ARIA2C_EXE), "-x", "16", "-s", "16", "-k", "1M", "-c", url]`,
  },
  {
    id: 7,
    title: 'رفع خطای HTTP Error 429: Too Many Requests روی زیرنویس‌های یوتیوب',
    errorSignature: 'HTTP Error 429: Too Many Requests when downloading en.* subtitles',
    problem:
      'درخواست همزمان تمام زیرنویس‌های فرعی انگلیسی (en.*,en) باعث می‌شد یوتیوب بعد از دانلود چند فایل اول (مثل en-CA و en-orig)، روی زیرنویس‌های بعدی خطای ۴۲۹ بدهد و کل دانلود ویدیو متوقف شود.',
    solution:
      'محدود کردن درخواست به فقط یک زیرنویس اصلی (--sub-lang en)، افزودن فلگ --ignore-errors و عدم درخواست مجدد زیرنویس در صورتی که فایل زیرنویس از تلاش قبلی در پوشه موجود است.',
    codeSnippet: `existing_subs = list(target_dir.glob(f"{video_id}*.en.vtt")) + list(target_dir.glob(f"{video_id}*.en.srt"))
if not existing_subs:
    yt_cmd.extend(["--write-subs", "--write-auto-subs", "--sub-lang", "en", "--sub-format", "vtt/srt/best"])
yt_cmd.append("--ignore-errors")`,
  },
  {
    id: 8,
    title: 'عبور ۱۰۰٪ از سد ضدربات ۲۰۲۶ یوتیوب (HTTP 403 & Sign in to confirm you’re not a bot)',
    errorSignature: "Sign in to confirm you're not a bot / SABR / PO Token / n-challenge HTTP 403",
    problem:
      'یوتیوب در سال ۲۰۲۶ سیستم ضدربات و توکن‌های استریم (SABR / PO Token) را روی آی‌پی‌های VPN به شدت سخت‌گیرانه کرده است.',
    solution:
      'آپدیت خودکار yt-dlp به آخرین نسخه روز در شروع اسکریپت (pip install -U yt-dlp) + تشخیص خودکار D:\\ai_project\\cookies.txt خروجی گرفته شده با افزونه Get cookies.txt LOCALLY و چرخش کلاینت‌های استخراج‌کننده.',
    codeSnippet: `subprocess.run([sys.executable, "-m", "pip", "install", "-U", "yt-dlp"], check=False)
if COOKIE_FILE.exists():
    yt_cmd.extend(["--cookies", str(COOKIE_FILE)])
yt_cmd.extend(["--extractor-args", "youtube:player_client=web,default"])`,
  },
];
