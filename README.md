

# 🎬 Movie Recommendation System (Streamlit + ML)

This is a **content-based movie recommendation system** built using **Python, Machine Learning, and Streamlit**.
The app recommends similar movies based on cosine similarity between movie features.

---

## 🚀 Features

* 🎥 Select a movie from a dropdown
* 🤖 Get top 5 recommended similar movies
* ⚡ Fast and interactive Streamlit UI
* 📊 Uses cosine similarity for recommendations

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **Pickle**

---

## 📂 Project Structure

```
recommend_movie/
│
├── app.py                 # Streamlit application
├── movies.pkl             # Movie dataset
├── similarity.pkl         # Similarity matrix (large file)
├── requirements.txt       # Project dependencies
├── .gitignore             # Ignored files & folders
└── README.md              # Project documentation
```

---

## ⚠️ Important Note About `similarity.pkl`

* The file `similarity.pkl` is **large (>100MB)**.
* GitHub does **not allow large files** without Git LFS.
* Streamlit Community Cloud **does NOT support Git LFS**.

### ✅ Recommended Solutions:

* Recompute similarity inside the app
* Or use **Hugging Face Spaces** for deployment
* Or reduce size using sparse matrices

---

## ▶️ How to Run Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/muhammadsaqibmughal/recommend_movie.git
cd recommend_movie
```

### 2️⃣ Create virtual environment (optional)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Streamlit app

```bash
streamlit run app.py
```

---

## 🌐 Deployment Options (Free)

* ✅ **Hugging Face Spaces** (recommended for large files)
* ⚠️ Streamlit Cloud (only if large `.pkl` removed)

---

## 📌 Future Improvements

* Add movie posters using TMDB API
* Improve recommendation accuracy
* Add search functionality
* Optimize similarity storage

---

## 👤 Author

**Muhammad Saqib Mughal**
📧 GitHub: [https://github.com/muhammadsaqibmughal](https://github.com/muhammadsaqibmughal)

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 🧠 Learn & build more ML apps

