# الـ Git / GitHub commands اللي اتعمل بيها المشروع (من VS Code Terminal)

```bash
# 1) إعداد أول مرة
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"

# 2) إنشاء الريبو
git init                      # يبدأ ريبو جديد
git status                    # يشوف الفايلات المتغيرة

# 3) أول commits
git add generate_data.py requirements.txt .gitignore
git commit -m "Add dataset generator script"
git add data/
git commit -m "Add sales dataset (2000 orders, 2024)"

# 4) branch جديد للـ visualization
git checkout -b feature/visualization     # (أو: git switch -c feature/visualization)
git add analysis.py charts/
git commit -m "Add analysis script and charts"
git add DASHBOARD_GUIDE.md
git commit -m "Add Tableau / Power BI dashboard guide"

# 5) الرجوع لـ main والـ merge
git checkout main
git merge feature/visualization
git branch                    # يعرض كل الـ branches

# 6) README
git add README.md
git commit -m "Add README"
git log --oneline --graph     # يعرض تاريخ الـ commits

# 7) الرفع على GitHub (بعد ما تعمل repo فاضي على github.com)
git remote add origin https://github.com/<username>/sales-dashboard.git
git branch -M main
git push -u origin main
git push -u origin feature/visualization

# 8) لو حد عدّل على GitHub
git pull origin main
```

## من غير Terminal (VS Code Source Control)
- **Source Control** (Ctrl+Shift+G) → `+` جنب الفايل = `git add`
- اكتب الرسالة واضغط **Commit** = `git commit`
- **Publish Branch / Sync Changes** = `git push`
- اسم الـ branch تحت على الشمال → **Create new branch** = `git checkout -b`
