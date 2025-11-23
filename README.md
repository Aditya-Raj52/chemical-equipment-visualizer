# 🧪 Chemical Equipment Parameter Visualizer

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Django](https://img.shields.io/badge/Django-4.2.7-green.svg)](https://www.djangoproject.com/)
[![React](https://img.shields.io/badge/React-18.0+-61DAFB.svg)](https://reactjs.org/)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15.9-41CD52.svg)](https://www.riverbankcomputing.com/software/pyqt/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A powerful hybrid web and desktop application for analyzing and visualizing chemical equipment parameters. Upload CSV files containing equipment data and get instant insights through interactive charts, statistics, and data tables.

![Project Banner](https://via.placeholder.com/1200x400/4F46E5/FFFFFF?text=Chemical+Equipment+Visualizer)

## ✨ Features

- 📊 **Dual Interface**: Web (React) and Desktop (PyQt5) applications
- 🔄 **Real-time Analysis**: Instant data processing and visualization
- 📈 **Interactive Charts**: Pie charts and bar graphs for data insights
- 💾 **Data Persistence**: SQLite database stores last 5 datasets
- 🎯 **Smart Analytics**: Automatic calculation of averages and distributions
- 🌐 **RESTful API**: Django-powered backend for seamless data handling
- 📱 **Responsive Design**: Modern UI that works on all screen sizes
- ⚡ **Fast Performance**: Pandas-powered data processing

## 🎬 Demo

### Web Application
![Web Demo](https://via.placeholder.com/800x500/6366F1/FFFFFF?text=Web+Application+Demo)

### Desktop Application
![Desktop Demo](https://via.placeholder.com/800x500/10B981/FFFFFF?text=Desktop+Application+Demo)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface Layer                 │
├────────────────────────┬────────────────────────────────┤
│   React Web App        │   PyQt5 Desktop App            │
│   (Chart.js)           │   (Matplotlib)                 │
└────────────┬───────────┴───────────┬────────────────────┘
             │                       │
             │    REST API Calls     │
             │                       │
┌────────────▼───────────────────────▼────────────────────┐
│              Django REST Framework Backend              │
│  ┌──────────────────────────────────────────────────┐   │
│  │  Upload  │  Analysis  │  Storage  │  Retrieval   │   │
│  └──────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────┘
                      │
         ┌────────────▼─────────────┐
         │   Pandas Data Processing │
         └────────────┬─────────────┘
                      │
         ┌────────────▼─────────────┐
         │   SQLite Database        │
         │   (Last 5 Datasets)      │
         └──────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.8+
Node.js 16+
npm or yarn
Git
```

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/chemical-equipment-visualizer.git
cd chemical-equipment-visualizer
```

### 2️⃣ Backend Setup (Django API)

```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start the server
python manage.py runserver
```

**Backend runs at:** `http://localhost:8000`

### 3️⃣ Web Frontend Setup (React)

```bash
# Open new terminal and navigate to frontend
cd frontend-web

# Install dependencies
npm install

# Start development server
npm start
```

**Web app opens at:** `http://localhost:3000`

### 4️⃣ Desktop Application Setup (PyQt5)

```bash
# Open new terminal and navigate to desktop app
cd desktop-app

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python desktop_app.py
```

## 📊 CSV File Format

Your CSV file should contain the following columns:

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Reactor A1,Reactor,150.5,25.3,350.2
Heat Exchanger B2,Heat Exchanger,200.8,18.5,280.7
Pump C3,Pump,120.3,45.2,85.4
```

**Required Columns:**
- `Equipment Name` - Name/ID of the equipment
- `Type` - Equipment type (Reactor, Pump, Heat Exchanger, etc.)
- `Flowrate` - Flow rate value (numeric)
- `Pressure` - Pressure value (numeric)
- `Temperature` - Temperature value (numeric)

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/upload/` | Upload CSV file for analysis |
| `GET` | `/api/datasets/` | Get all datasets (last 5) |
| `GET` | `/api/datasets/{id}/` | Get specific dataset details |
| `GET` | `/api/summary/` | Get summary statistics |

### Example API Usage

**Upload CSV:**
```bash
curl -X POST http://localhost:8000/api/upload/ \
  -F "file=@equipment_data.csv"
```

**Get Datasets:**
```bash
curl http://localhost:8000/api/datasets/
```

**Response:**
```json
{
  "id": 1,
  "filename": "equipment_data.csv",
  "total_count": 20,
  "avg_flowrate": 142.35,
  "avg_pressure": 23.47,
  "avg_temperature": 195.68,
  "equipment_types": {
    "Reactor": 5,
    "Heat Exchanger": 4,
    "Pump": 3,
    "Tank": 2
  },
  "uploaded_at": "2024-11-23T10:30:00Z"
}
```

## 📁 Project Structure

```
chemical-equipment-visualizer/
│
├── backend/                          # Django REST API
│   ├── chemical_equipment_api/
│   │   ├── __init__.py
│   │   ├── settings.py              # Django settings
│   │   ├── urls.py                  # Main URL routing
│   │   └── wsgi.py
│   ├── equipment/                    # Equipment app
│   │   ├── models.py                # Database models
│   │   ├── views.py                 # API views
│   │   ├── serializers.py           # DRF serializers
│   │   └── urls.py                  # App URL routing
│   ├── manage.py
│   ├── requirements.txt
│   └── db.sqlite3
│
├── frontend-web/                     # React Web App
│   ├── public/
│   ├── src/
│   │   ├── App.js                   # Main React component
│   │   └── index.js
│   ├── package.json
│   └── README.md
│
├── desktop-app/                      # PyQt5 Desktop App
│   ├── desktop_app.py               # Main application
│   └── requirements.txt
│
├── sample_data/
│   └── equipment_data.csv           # Sample CSV file
│
├── .gitignore
├── LICENSE
└── README.md
```

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Backend Framework** | Django | 4.2.7 |
| **REST API** | Django REST Framework | 3.14.0 |
| **Data Processing** | Pandas | 2.1.3 |
| **Database** | SQLite | 3.x |
| **Web Frontend** | React.js | 18.0+ |
| **Web Charts** | Recharts | 2.5+ |
| **Desktop Framework** | PyQt5 | 5.15.9 |
| **Desktop Charts** | Matplotlib | 3.7.2 |
| **CORS Handling** | django-cors-headers | 4.3.0 |
| **HTTP Requests** | Requests | 2.31.0 |


## 🎯 Usage Examples

### Web Application

1. **Open your browser** and navigate to `http://localhost:3000`
2. **Click** "Browse CSV File" button
3. **Select** your equipment data CSV file
4. **Click** "Upload & Analyze"
5. **View** summary statistics, charts, and data table

### Desktop Application

1. **Run** `python desktop_app.py`
2. **Click** "Browse CSV File" button in the application
3. **Select** your CSV file from the file dialog
4. **Click** "Upload & Analyze"
5. **Switch** between "Data Table" and "Visualizations" tabs
6. **Explore** Matplotlib-rendered charts

### API Integration

```python
import requests

# Upload CSV
with open('equipment_data.csv', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8000/api/upload/', files=files)
    data = response.json()
    print(f"Uploaded dataset ID: {data['id']}")

# Get summary
response = requests.get('http://localhost:8000/api/summary/')
summary = response.json()
print(f"Total datasets: {summary['total_datasets']}")
```

## 🧪 Testing

### Run Backend Tests

```bash
cd backend
python manage.py test
```

### Test with Sample Data

```bash
# Use the provided sample CSV file
cd sample_data
# Upload via web interface or desktop app
```

### API Testing with cURL

```bash
# Test upload endpoint
curl -X POST http://localhost:8000/api/upload/ \
  -F "file=@sample_data/equipment_data.csv"

# Test get datasets
curl http://localhost:8000/api/datasets/ | json_pp

# Test summary
curl http://localhost:8000/api/summary/ | json_pp
```

## 🐛 Troubleshooting

### Common Issues

**1. CORS Errors in Web App**
```python
# In backend/chemical_equipment_api/settings.py
CORS_ALLOW_ALL_ORIGINS = True
```

**2. Port Already in Use**
```bash
# Change Django port
python manage.py runserver 8001

# Change React port
PORT=3001 npm start
```

**3. PyQt5 Import Error**
```bash
pip uninstall PyQt5
pip install PyQt5==5.15.9
```

**4. Database Locked**
```bash
rm backend/db.sqlite3
cd backend
python manage.py migrate
```

**5. Module Not Found**
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

## 🚀 Deployment

### Backend (Heroku)

```bash
# Install Heroku CLI
heroku create your-app-name
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
heroku run python manage.py migrate
```

### Frontend (Netlify)

```bash
cd frontend-web
npm run build
# Drag and drop 'build' folder to Netlify
```

### Desktop App (PyInstaller)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed desktop_app.py
# Find executable in 'dist' folder
```

## 📈 Roadmap

- [ ] Add data export functionality (Excel, PDF)
- [ ] Implement user authentication
- [ ] Add data filtering and search
- [ ] Real-time data updates with WebSockets
- [ ] Advanced analytics (trend analysis, predictions)
- [ ] Multi-language support
- [ ] Dark mode theme
- [ ] Mobile application (React Native)
- [ ] Cloud storage integration
- [ ] Automated report generation

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write unit tests for new features
- Update documentation as needed
- Maintain backward compatibility

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## 👨‍💻 Authors

- **Your Name** - *Initial work* - [YourGitHub](https://github.com/yourusername)

See also the list of [contributors](https://github.com/yourusername/chemical-equipment-visualizer/contributors) who participated in this project.

## 🙏 Acknowledgments

- [Django REST Framework](https://www.django-rest-framework.org/) for excellent API tools
- [React](https://reactjs.org/) for powerful UI framework
- [Recharts](https://recharts.org/) for beautiful charts
- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/) for desktop GUI
- [Matplotlib](https://matplotlib.org/) for visualization
- [Pandas](https://pandas.pydata.org/) for data processing
- All contributors and testers
- 
## 📊 Project Statistics

![GitHub stars](https://img.shields.io/github/stars/yourusername/chemical-equipment-visualizer?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/chemical-equipment-visualizer?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/yourusername/chemical-equipment-visualizer?style=social)
![GitHub repo size](https://img.shields.io/github/repo-size/yourusername/chemical-equipment-visualizer)
![GitHub language count](https://img.shields.io/github/languages/count/yourusername/chemical-equipment-visualizer)
![GitHub top language](https://img.shields.io/github/languages/top/yourusername/chemical-equipment-visualizer)
![GitHub last commit](https://img.shields.io/github/last-commit/yourusername/chemical-equipment-visualizer)

---

<div align="center">
  
  <sub>Built with Django, React, and PyQt5</sub>
</div>

<div align="center">
  <a href="#-chemical-equipment-parameter-visualizer">Back to Top ⬆️</a>
</div>
