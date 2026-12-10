
import streamlit as st

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Engineering Academy",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background-color: #0e1117;
    }

    /* Main content width */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Main headings */
    h1, h2, h3 {
        color: #f1f5f9;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #151b27;
    }

    /* Custom hero section */
    .hero {
        padding: 30px;
        border-radius: 15px;
        background: linear-gradient(120deg, #172554, #312e81);
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 36px;
    }

    .hero p {
        color: #dbeafe;
        font-size: 16px;
    }

    /* Small section labels */
    .section-label {
        color: #93c5fd;
        font-size: 13px;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* Resource cards */
    .resource-card {
        background-color: #1e293b;
        border: 1px solid #334155;
        padding: 18px;
        border-radius: 12px;
        margin-bottom: 12px;
    }

    .resource-card h4 {
        color: #e2e8f0;
        margin-bottom: 8px;
    }

    .resource-card p {
        color: #cbd5e1;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 15px;
        border: 1px solid #334155;
        border-radius: 12px;
    }

    /* Progress bar */
    .stProgress > div > div > div > div {
        background-color: #3b82f6;
    }

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. APPLICATION HEADER
# =========================================================

st.markdown("""
<div class="hero">
    <p class="section-label">YOUR PERSONAL LEARNING SPACE</p>
    <h1>🤖 AI Engineering Academy</h1>
    <p>
        Learn Artificial Intelligence step by step.
        Explore concepts, study resources, practice and build projects.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 4. LEARNING RESOURCES DATABASE
# =========================================================

def create_subtopic(topics, videos, documentation, practice, project):
    return {
        "topics": topics,
        "videos": videos,
        "documentation": documentation,
        "practice": practice,
        "project": project
    }


resources = {

    # -----------------------------------------------------
    # PYTHON
    # -----------------------------------------------------

    "Python Programming": {

        "description": "Build strong Python programming fundamentals.",

        "subtopics": {

            "Python Basics": create_subtopic(
                [
                    "Variables and Data Types",
                    "Operators",
                    "Conditional Statements",
                    "Loops",
                    "Strings"
                ],
                {
                    "CampusX Python": "https://www.youtube.com/results?search_query=CampusX+Python+playlist",
                    "Corey Schafer Python": "https://www.youtube.com/results?search_query=Corey+Schafer+Python+tutorial"
                },
                {
                    "Python Documentation": "https://docs.python.org/3/"
                },
                {
                    "HackerRank Python": "https://www.hackerrank.com/domains/python",
                    "W3Schools Python": "https://www.w3schools.com/python/"
                },
                "Build a command-line calculator and a number guessing game."
            ),

            "Functions and OOP": create_subtopic(
                [
                    "Functions",
                    "Arguments and Return Values",
                    "Lambda Functions",
                    "Classes and Objects",
                    "Inheritance",
                    "Polymorphism"
                ],
                {
                    "Corey Schafer OOP": "https://www.youtube.com/results?search_query=Corey+Schafer+Python+OOP"
                },
                {
                    "Python Classes": "https://docs.python.org/3/tutorial/classes.html"
                },
                {
                    "LeetCode": "https://leetcode.com/",
                    "HackerRank": "https://www.hackerrank.com/"
                },
                "Build a student management system using Python classes."
            ),

            "NumPy and Pandas": create_subtopic(
                [
                    "NumPy Arrays",
                    "Array Operations",
                    "Indexing and Slicing",
                    "Pandas Series",
                    "DataFrames",
                    "Data Cleaning",
                    "Data Manipulation"
                ],
                {
                    "CampusX NumPy and Pandas": "https://www.youtube.com/results?search_query=CampusX+NumPy+Pandas"
                },
                {
                    "NumPy": "https://numpy.org/doc/",
                    "Pandas": "https://pandas.pydata.org/docs/"
                },
                {
                    "Kaggle": "https://www.kaggle.com/",
                    "Google Colab": "https://colab.research.google.com/"
                },
                "Perform exploratory data analysis on a real-world dataset."
            )
        }
    },


    # -----------------------------------------------------
    # MATHEMATICS
    # -----------------------------------------------------

    "Mathematics for Machine Learning": {

        "description": "Understand the mathematical foundations behind machine learning.",

        "subtopics": {

            "Linear Algebra": create_subtopic(
                [
                    "Scalars, Vectors and Matrices",
                    "Matrix Operations",
                    "Dot Product",
                    "Eigenvalues and Eigenvectors"
                ],
                {
                    "3Blue1Brown Linear Algebra": "https://www.youtube.com/results?search_query=3Blue1Brown+Linear+Algebra"
                },
                {
                    "NumPy Linear Algebra": "https://numpy.org/doc/stable/reference/routines.linalg.html"
                },
                {
                    "Khan Academy": "https://www.khanacademy.org/math/linear-algebra"
                },
                "Implement basic matrix operations using NumPy."
            ),

            "Calculus and Statistics": create_subtopic(
                [
                    "Functions and Derivatives",
                    "Partial Derivatives",
                    "Gradient Descent",
                    "Probability",
                    "Mean, Median and Variance",
                    "Probability Distributions"
                ],
                {
                    "StatQuest Statistics": "https://www.youtube.com/results?search_query=StatQuest+Statistics",
                    "3Blue1Brown Calculus": "https://www.youtube.com/results?search_query=3Blue1Brown+Calculus"
                },
                {
                    "SciPy Statistics": "https://docs.scipy.org/doc/scipy/reference/stats.html"
                },
                {
                    "Khan Academy": "https://www.khanacademy.org/math/statistics-probability"
                },
                "Implement gradient descent for a simple mathematical function."
            )
        }
    },


    # -----------------------------------------------------
    # MACHINE LEARNING
    # -----------------------------------------------------

    "Machine Learning": {

        "description": "Learn machine learning algorithms and build predictive models.",

        "subtopics": {

            "Introduction to ML": create_subtopic(
                [
                    "What is Machine Learning?",
                    "Supervised Learning",
                    "Unsupervised Learning",
                    "Training and Testing Data",
                    "Overfitting and Underfitting"
                ],
                {
                    "CampusX 100 Days of ML": "https://www.youtube.com/results?search_query=CampusX+100+days+of+machine+learning",
                    "StatQuest ML": "https://www.youtube.com/results?search_query=StatQuest+Machine+Learning"
                },
                {
                    "Scikit-learn": "https://scikit-learn.org/stable/user_guide.html"
                },
                {
                    "Kaggle": "https://www.kaggle.com/",
                    "Google Colab": "https://colab.research.google.com/"
                },
                "Build a basic machine learning prediction model."
            ),

            "Regression Algorithms": create_subtopic(
                [
                    "Simple Linear Regression",
                    "Multiple Linear Regression",
                    "Cost Function",
                    "Gradient Descent",
                    "Polynomial Regression",
                    "Evaluation Metrics"
                ],
                {
                    "CampusX Linear Regression": "https://www.youtube.com/results?search_query=CampusX+Linear+Regression",
                    "StatQuest Regression": "https://www.youtube.com/results?search_query=StatQuest+Linear+Regression"
                },
                {
                    "Scikit-learn Linear Models": "https://scikit-learn.org/stable/modules/linear_model.html"
                },
                {
                    "Kaggle Datasets": "https://www.kaggle.com/datasets"
                },
                "Predict house prices using regression algorithms."
            ),

            "Classification Algorithms": create_subtopic(
                [
                    "Logistic Regression",
                    "K-Nearest Neighbours",
                    "Decision Trees",
                    "Random Forest",
                    "Support Vector Machines",
                    "Naive Bayes",
                    "Confusion Matrix",
                    "Precision and Recall"
                ],
                {
                    "CampusX Classification": "https://www.youtube.com/results?search_query=CampusX+Classification+Machine+Learning",
                    "StatQuest Classification": "https://www.youtube.com/results?search_query=StatQuest+Classification"
                },
                {
                    "Scikit-learn Classification": "https://scikit-learn.org/stable/supervised_learning.html"
                },
                {
                    "Kaggle": "https://www.kaggle.com/competitions"
                },
                "Build a customer churn prediction or transaction anomaly detection model."
            ),

            "Unsupervised Learning": create_subtopic(
                [
                    "Clustering",
                    "K-Means",
                    "Hierarchical Clustering",
                    "DBSCAN",
                    "Principal Component Analysis"
                ],
                {
                    "CampusX Unsupervised Learning": "https://www.youtube.com/results?search_query=CampusX+Unsupervised+Learning"
                },
                {
                    "Scikit-learn Clustering": "https://scikit-learn.org/stable/modules/clustering.html",
                    "Scikit-learn PCA": "https://scikit-learn.org/stable/modules/decomposition.html"
                },
                {
                    "Kaggle": "https://www.kaggle.com/"
                },
                "Create a customer segmentation model."
            )
        }
    },


    # -----------------------------------------------------
    # DEEP LEARNING
    # -----------------------------------------------------

    "Deep Learning": {

        "description": "Learn neural networks and deep learning architectures.",

        "subtopics": {

            "Neural Networks": create_subtopic(
                [
                    "Artificial Neurons",
                    "Perceptrons",
                    "Activation Functions",
                    "Forward Propagation",
                    "Backpropagation",
                    "Loss Functions",
                    "Optimizers"
                ],
                {
                    "3Blue1Brown Neural Networks": "https://www.youtube.com/results?search_query=3Blue1Brown+Neural+Networks",
                    "Andrej Karpathy Neural Networks": "https://www.youtube.com/results?search_query=Andrej+Karpathy+Neural+Networks"
                },
                {
                    "PyTorch Tutorials": "https://pytorch.org/tutorials/"
                },
                {
                    "Google Colab": "https://colab.research.google.com/",
                    "Kaggle": "https://www.kaggle.com/"
                },
                "Build a neural network to classify handwritten digits."
            ),

            "CNN and RNN": create_subtopic(
                [
                    "Convolutional Neural Networks",
                    "Convolution and Pooling",
                    "Image Classification",
                    "Recurrent Neural Networks",
                    "LSTM and GRU"
                ],
                {
                    "CNN Tutorials": "https://www.youtube.com/results?search_query=CampusX+CNN+Deep+Learning",
                    "RNN and LSTM": "https://www.youtube.com/results?search_query=CampusX+RNN+LSTM"
                },
                {
                    "PyTorch": "https://pytorch.org/docs/stable/"
                },
                {
                    "Kaggle Computer Vision": "https://www.kaggle.com/competitions?tagIds=13207"
                },
                "Build an image classification or sentiment classification model."
            )
        }
    },


    # -----------------------------------------------------
    # NLP
    # -----------------------------------------------------

    "Natural Language Processing": {

        "description": "Learn how computers process and understand human language.",

        "subtopics": {

            "Text Preprocessing": create_subtopic(
                [
                    "Tokenization",
                    "Stopword Removal",
                    "Stemming",
                    "Lemmatization",
                    "Regular Expressions",
                    "Text Cleaning"
                ],
                {
                    "CampusX NLP": "https://www.youtube.com/results?search_query=CampusX+NLP"
                },
                {
                    "NLTK": "https://www.nltk.org/",
                    "spaCy": "https://spacy.io/usage"
                },
                {
                    "Kaggle": "https://www.kaggle.com/"
                },
                "Build a text preprocessing pipeline for movie descriptions."
            ),

            "Text Representation": create_subtopic(
                [
                    "Bag of Words",
                    "TF-IDF",
                    "Word2Vec",
                    "Word Embeddings",
                    "Cosine Similarity"
                ],
                {
                    "CampusX NLP Vectorization": "https://www.youtube.com/results?search_query=CampusX+NLP+TF+IDF+Word2Vec"
                },
                {
                    "Scikit-learn Text Feature Extraction": "https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction"
                },
                {
                    "Google Colab": "https://colab.research.google.com/"
                },
                "Build a duplicate question detection system."
            ),

            "Transformers": create_subtopic(
                [
                    "Attention Mechanism",
                    "Self-Attention",
                    "Encoder and Decoder",
                    "BERT",
                    "GPT",
                    "Transformer Architecture"
                ],
                {
                    "3Blue1Brown Transformers": "https://www.youtube.com/results?search_query=3Blue1Brown+Transformers",
                    "Andrej Karpathy GPT": "https://www.youtube.com/results?search_query=Andrej+Karpathy+GPT"
                },
                {
                    "Hugging Face Course": "https://huggingface.co/learn/nlp-course/"
                },
                {
                    "Hugging Face Models": "https://huggingface.co/models"
                },
                "Build a text classification system using a pretrained transformer."
            )
        }
    },


    # -----------------------------------------------------
    # LLM
    # -----------------------------------------------------

    "Large Language Models": {

        "description": "Understand, use and customize large language models.",

        "subtopics": {

            "LLM Fundamentals": create_subtopic(
                [
                    "What are LLMs?",
                    "Tokens and Tokenization",
                    "Embeddings",
                    "Pretraining",
                    "Fine-tuning",
                    "Inference"
                ],
                {
                    "Andrej Karpathy LLM": "https://www.youtube.com/results?search_query=Andrej+Karpathy+LLM"
                },
                {
                    "Hugging Face": "https://huggingface.co/docs"
                },
                {
                    "Hugging Face Models": "https://huggingface.co/models"
                },
                "Build a simple application using an open-source language model."
            ),

            "Prompt Engineering": create_subtopic(
                [
                    "Prompt Design",
                    "Zero-shot Prompting",
                    "Few-shot Prompting",
                    "Chain of Thought",
                    "Structured Outputs"
                ],
                {
                    "Prompt Engineering Tutorials": "https://www.youtube.com/results?search_query=Prompt+Engineering+Tutorial"
                },
                {
                    "OpenAI Prompt Engineering Guide": "https://platform.openai.com/docs/guides/prompt-engineering"
                },
                {
                    "Prompt Engineering Guide": "https://www.promptingguide.ai/"
                },
                "Build a research paper summarizer using an LLM."
            )
        }
    },


    # -----------------------------------------------------
    # RAG
    # -----------------------------------------------------

    "RAG and Vector Databases": {

        "description": "Build applications that retrieve information and generate grounded answers.",

        "subtopics": {

            "Retrieval Augmented Generation": create_subtopic(
                [
                    "What is RAG?",
                    "Document Loading",
                    "Text Splitting",
                    "Embeddings",
                    "Vector Search",
                    "Retrieval",
                    "Answer Generation"
                ],
                {
                    "RAG Tutorials": "https://www.youtube.com/results?search_query=RAG+Retrieval+Augmented+Generation+tutorial"
                },
                {
                    "LangChain RAG": "https://python.langchain.com/docs/tutorials/rag/"
                },
                {
                    "Hugging Face": "https://huggingface.co/"
                },
                "Build a PDF question-answering application."
            ),

            "Vector Databases": create_subtopic(
                [
                    "Vector Embeddings",
                    "Similarity Search",
                    "ChromaDB",
                    "FAISS",
                    "Pinecone"
                ],
                {
                    "Vector Database Tutorials": "https://www.youtube.com/results?search_query=Vector+Database+ChromaDB+FAISS+tutorial"
                },
                {
                    "ChromaDB": "https://docs.trychroma.com/",
                    "FAISS": "https://faiss.ai/"
                },
                {
                    "ChromaDB": "https://docs.trychroma.com/"
                },
                "Build a semantic search engine over a collection of documents."
            )
        }
    },


    # -----------------------------------------------------
    # AI AGENTS
    # -----------------------------------------------------

    "AI Agents": {

        "description": "Learn to build AI systems that can reason, use tools and perform tasks.",

        "subtopics": {

            "Agent Fundamentals": create_subtopic(
                [
                    "What are AI Agents?",
                    "LLM-based Agents",
                    "Tools and Function Calling",
                    "Memory",
                    "Planning and Reasoning"
                ],
                {
                    "AI Agent Tutorials": "https://www.youtube.com/results?search_query=AI+Agents+Tutorial"
                },
                {
                    "LangGraph": "https://docs.langchain.com/oss/python/langgraph/overview"
                },
                {
                    "LangChain": "https://python.langchain.com/"
                },
                "Build a research assistant that can search and summarize information."
            ),

            "Agent Frameworks": create_subtopic(
                [
                    "LangChain",
                    "LangGraph",
                    "Multi-Agent Systems",
                    "Agent Workflows",
                    "Tool Integration"
                ],
                {
                    "LangChain Tutorials": "https://www.youtube.com/results?search_query=LangChain+AI+Agents+tutorial",
                    "LangGraph Tutorials": "https://www.youtube.com/results?search_query=LangGraph+tutorial"
                },
                {
                    "LangChain": "https://python.langchain.com/",
                    "LangGraph": "https://docs.langchain.com/oss/python/langgraph/overview"
                },
                {
                    "GitHub": "https://github.com/"
                },
                "Build a multi-step AI agent that researches a topic and creates a report."
            )
        }
    },


    # -----------------------------------------------------
    # DEPLOYMENT
    # -----------------------------------------------------

    "Deployment and MLOps": {

        "description": "Deploy AI applications and make them usable by real users.",

        "subtopics": {

            "Application Development": create_subtopic(
                [
                    "Streamlit",
                    "FastAPI",
                    "REST APIs",
                    "Frontend and Backend Basics"
                ],
                {
                    "Streamlit Tutorials": "https://www.youtube.com/results?search_query=Streamlit+complete+tutorial",
                    "FastAPI Tutorials": "https://www.youtube.com/results?search_query=FastAPI+complete+tutorial"
                },
                {
                    "Streamlit": "https://docs.streamlit.io/",
                    "FastAPI": "https://fastapi.tiangolo.com/"
                },
                {
                    "Streamlit Gallery": "https://streamlit.io/gallery"
                },
                "Deploy an interactive machine learning prediction application."
            ),

            "Deployment and MLOps": create_subtopic(
                [
                    "Git and GitHub",
                    "Docker Basics",
                    "Model Deployment",
                    "Experiment Tracking",
                    "Model Monitoring",
                    "Cloud Deployment"
                ],
                {
                    "MLOps Tutorials": "https://www.youtube.com/results?search_query=MLOps+beginner+tutorial"
                },
                {
                    "Docker": "https://docs.docker.com/",
                    "MLflow": "https://mlflow.org/docs/latest/index.html"
                },
                {
                    "GitHub": "https://github.com/",
                    "Hugging Face Spaces": "https://huggingface.co/spaces"
                },
                "Deploy an end-to-end AI application with a public interface."
            )
        }
    }
}


# =========================================================
# 5. SESSION STATE
# =========================================================

if "completed_topics" not in st.session_state:
    st.session_state.completed_topics = set()


# =========================================================
# 6. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.title("🤖 AI Academy")

    st.caption("Your AI Engineering learning companion")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Learning Roadmap",
            "Explore Courses"
        ]
    )

    st.divider()

    total_subtopics = sum(
        len(topic["subtopics"])
        for topic in resources.values()
    )

    completed_count = len(st.session_state.completed_topics)

    st.subheader("Your Progress")

    st.progress(completed_count / total_subtopics)

    st.write(f"{completed_count} of {total_subtopics} completed")

    st.divider()

    st.caption("Made with Streamlit")
    st.caption("AI Engineering Academy | 2026")


# =========================================================
# 7. DASHBOARD PAGE
# =========================================================

if page == "Dashboard":

    st.header("👋 Welcome to Your Dashboard")

    st.write(
        "Your journey to becoming an AI Engineer starts here. "
        "Explore the roadmap, learn new concepts and build projects."
    )

    # Dashboard metrics

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Learning Modules",
            len(resources)
        )

    with col2:
        st.metric(
            "Total Subtopics",
            total_subtopics
        )

    with col3:
        st.metric(
            "Completed",
            completed_count
        )

    st.divider()

    # Overall progress

    st.subheader("📊 Overall Learning Progress")

    progress = completed_count / total_subtopics

    st.progress(progress)

    st.write(f"**{progress * 100:.1f}% completed**")

    st.divider()

    # Course cards

    st.subheader("📚 Your Learning Modules")

    course_names = list(resources.keys())

    for start in range(0, len(course_names), 2):

        columns = st.columns(2)

        for column, course in zip(
            columns,
            course_names[start:start + 2]
        ):

            with column:

                subtopic_count = len(
                    resources[course]["subtopics"]
                )

                st.markdown(
                    f"""
                    <div class="resource-card">
                        <h4>📘 {course}</h4>
                        <p>{resources[course]["description"]}</p>
                        <p>{subtopic_count} learning subtopics</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()

    st.subheader("🎯 Learning Tip")

    st.info(
        "Do not just watch tutorials. For every concept, "
        "write code, solve exercises and build a small project."
    )


# =========================================================
# 8. LEARNING ROADMAP PAGE
# =========================================================

elif page == "Learning Roadmap":

    st.header("🗺️ AI Engineering Roadmap")

    st.write(
        "Follow these modules in sequence to build your AI Engineering skills."
    )

    for index, (course, data) in enumerate(resources.items(), start=1):

        with st.expander(
            f"{index}. {course}",
            expanded=False
        ):

            st.write(data["description"])

            st.markdown("**Subtopics:**")

            for subtopic in data["subtopics"]:

                st.write(f"📌 {subtopic}")


# =========================================================
# 9. EXPLORE COURSES PAGE
# =========================================================

elif page == "Explore Courses":

    st.header("📚 Explore Learning Modules")

    st.write(
        "Choose a module and subtopic to access its complete learning material."
    )

    # Course selection

    selected_topic = st.selectbox(
        "Select a Learning Module",
        list(resources.keys())
    )

    topic_data = resources[selected_topic]

    st.markdown(
        f"""
        <div class="resource-card">
            <h4>📘 {selected_topic}</h4>
            <p>{topic_data["description"]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Subtopic selection

    selected_subtopic = st.selectbox(
        "Select a Subtopic",
        list(topic_data["subtopics"].keys())
    )

    subtopic_data = topic_data["subtopics"][selected_subtopic]

    st.divider()

    st.header(f"📖 {selected_subtopic}")

    st.caption(f"Learning Module: {selected_topic}")

    # Tabs for different types of resources

    syllabus_tab, videos_tab, docs_tab, practice_tab, project_tab = st.tabs(
        [
            "📋 Syllabus",
            "🎥 Videos",
            "📒 Documentation",
            "💻 Practice",
            "🚀 Project"
        ]
    )

    # -----------------------------------------------------
    # SYLLABUS TAB
    # -----------------------------------------------------

    with syllabus_tab:

        st.subheader("Topics to Cover")

        for index, item in enumerate(
            subtopic_data["topics"],
            start=1
        ):

            st.markdown(
                f"""
                <div class="resource-card">
                    <p><b>{index}.</b> {item}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    # -----------------------------------------------------
    # VIDEOS TAB
    # -----------------------------------------------------

    with videos_tab:

        st.subheader("🎥 Video Learning Resources")

        st.write(
            "Use these resources to understand the concepts through lectures."
        )

        for name, link in subtopic_data["videos"].items():

            st.markdown(f"▶️ [{name}]({link})")

    # -----------------------------------------------------
    # DOCUMENTATION TAB
    # -----------------------------------------------------

    with docs_tab:

        st.subheader("📒 Documentation and Study Material")

        st.write(
            "Refer to official documentation for detailed explanations."
        )

        for name, link in subtopic_data["documentation"].items():

            st.markdown(f"📖 [{name}]({link})")

    # -----------------------------------------------------
    # PRACTICE TAB
    # -----------------------------------------------------

    with practice_tab:

        st.subheader("💻 Practice Platforms")

        st.write(
            "Apply your knowledge through exercises and coding practice."
        )

        for name, link in subtopic_data["practice"].items():

            st.markdown(f"🔗 [{name}]({link})")

    # -----------------------------------------------------
    # PROJECT TAB
    # -----------------------------------------------------

    with project_tab:

        st.subheader("🚀 Practical Project")

        st.success(subtopic_data["project"])

        st.write(
            "Try to complete this project independently "
            "after studying the subtopic."
        )

    st.divider()

    # -----------------------------------------------------
    # COMPLETION TRACKER
    # -----------------------------------------------------

    st.subheader("✅ Learning Completion")

    progress_key = f"{selected_topic} - {selected_subtopic}"

    is_completed = st.checkbox(
        "I have completed this subtopic",
        key=f"completed_{selected_topic}_{selected_subtopic}"
    )

    if is_completed:
        st.session_state.completed_topics.add(progress_key)
    else:
        st.session_state.completed_topics.discard(progress_key)

    if is_completed:
        st.success("Great work! This subtopic is marked as completed.")

    # Current module progress

    module_subtopics = list(topic_data["subtopics"].keys())

    module_completed = sum(
        1
        for subtopic in module_subtopics
        if f"{selected_topic} - {subtopic}"
        in st.session_state.completed_topics
    )

    st.write(
        f"Module progress: {module_completed}/{len(module_subtopics)} subtopics"
    )

    st.progress(
        module_completed / len(module_subtopics)
    )


# =========================================================
# 10. FOOTER
# =========================================================

st.divider()

st.caption(
    "AI Engineering Academy | Learn • Practice • Build • Deploy"
)
