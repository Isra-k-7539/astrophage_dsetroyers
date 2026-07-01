# LunarAI - Chandrayaan-2 Ice Detection Platform

AI-Powered Decision Support Platform for Lunar Ice Detection, Landing Site Selection, and Autonomous Rover Navigation.

## 🌙 Overview

LunarAI is a comprehensive full-stack platform that uses artificial intelligence to analyze Chandrayaan-2 radar and imagery data for detecting subsurface water ice, identifying safe landing zones, and planning autonomous rover traverses on the lunar south pole.

## 🚀 Features

### Core Capabilities
- **Ice Detection**: U-Net + Vision Transformer ensemble for subsurface ice segmentation
- **Landing Site Analysis**: XGBoost-based ranking with SHAP explainability
- **Rover Path Planning**: Reinforcement learning (PPO) for autonomous navigation
- **Hazard Detection**: YOLOv11 real-time crater, boulder, and slope detection
- **AI Assistant**: RAG-based lunar knowledge system
- **3D Visualization**: Interactive moon terrain with CesiumJS/Three.js
- **Mission Simulation**: Digital twin for mission planning and testing

### Data Integration
- **ISRO**: Chandrayaan-2 DFSAR, OHRC Imagery, IIRS Spectral Data
- **NASA**: LROC NAC/WAC Images, LOLA DEM, Mini-RF Radar
- **USGS**: Lunar GIS Data, DEM Data
- **ESA**: SMART-1 Data

### AI/ML Models
- U-Net (Ice Segmentation)
- DeepLabV3+ (Terrain Segmentation)
- YOLOv11 (Hazard Detection)
- Mask R-CNN (Crater Detection)
- EfficientNet (Image Classification)
- Vision Transformer (Surface Analysis)
- XGBoost (Landing Site Ranking)
- Random Forest (Risk Prediction)
- LSTM (Thermal Prediction)
- Reinforcement Learning (Rover Navigation)
- Graph Neural Network (Mission Planning)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Scientists / Mission Control              │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│              React + Next.js Frontend (TypeScript)          │
│              Tailwind CSS + Framer Motion + Lucide          │
└─────────────────────────────────────────────────────────────┘
                              │
                    Authentication (JWT/OAuth)
                              │
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Backend (Python)                 │
│              Celery + Redis + SQLAlchemy + Pydantic          │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Data Sources & APIs                       │
│  ISRO Bhuvan │ NASA LROC │ LOLA DEM │ USGS │ ESA           │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Data Processing Pipeline                   │
│  Image Enhancement │ Data Fusion │ Feature Extraction        │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                      AI/ML Engine                            │
│  CNN │ U-Net │ YOLO │ Mask R-CNN │ ViT │ XGBoost │ LSTM     │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Decision Engine                           │
│  Landing Recommendation │ Hazard Detection │ Rover Planning  │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Explainable AI                            │
│  SHAP │ LIME │ Model Interpretability                       │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Storage & Database                        │
│  PostgreSQL + PostGIS │ MongoDB │ Redis │ Firebase Storage  │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│              Interactive Dashboard & Visualization            │
│  3D Moon Viewer │ Analytics │ Reports │ Mission Simulator   │
└─────────────────────────────────────────────────────────────┘
```

## 📋 Technology Stack

### Frontend
- React 18
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- Framer Motion
- Three.js
- CesiumJS
- Leaflet
- Chart.js / Recharts
- Lucide React Icons
- Zustand (State Management)
- React Hook Form
- Axios

### Backend
- Python 3.11
- FastAPI
- Celery (Task Queue)
- Redis (Cache & Message Broker)
- SQLAlchemy (ORM)
- Pydantic (Validation)
- JWT Authentication

### Database
- PostgreSQL 15 with PostGIS (Geospatial data)
- MongoDB (Unstructured data, satellite images)
- Redis (Caching, sessions)

### AI/ML
- TensorFlow 2.15
- PyTorch 2.1
- Scikit-learn
- OpenCV
- GDAL / Rasterio (Geospatial data processing)
- XGBoost / LightGBM
- SHAP / LIME (Explainable AI)
- MLflow (Model tracking)
- Ultralytics (YOLOv11)

### Cloud & DevOps
- Docker
- Docker Compose
- Kubernetes (Optional)
- GitHub Actions (CI/CD)
- AWS / Azure / GCP (Deployment options)

## 🛠️ Installation

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 15 with PostGIS
- MongoDB 7.0
- Redis 7.0
- Docker & Docker Compose (optional)

### Quick Start with Docker

1. Clone the repository:
```bash
git clone <repository-url>
cd lunar-ice
```

2. Configure environment variables:
```bash
cp backend/.env.example backend/.env
cp frontend/.env.local.example frontend/.env.local
```

3. Start all services with Docker Compose:
```bash
docker-compose up -d
```

4. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Manual Installation

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run database migrations:
```bash
# Create PostgreSQL database with PostGIS extension
createdb lunar_ice
psql lunar_ice -c "CREATE EXTENSION postgis;"
```

6. Start the backend server:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment:
```bash
cp .env.local.example .env.local
```

4. Start the development server:
```bash
npm run dev
```

## 📊 Database Schema

### PostgreSQL Tables (Structured Data)
- `users` - User accounts and authentication
- `research_projects` - Research project management
- `ice_predictions` - Ice detection results
- `landing_sites` - Landing site candidates and rankings
- `hazards` - Detected hazards
- `rover_paths` - Rover traverse plans
- `terrain_data` - Terrain elevation and slope data
- `thermal_data` - Surface temperature data
- `ai_models` - AI model metadata
- `mission_logs` - Mission activity logs
- `notifications` - User notifications
- `audit_logs` - Security audit trail

### MongoDB Collections (Unstructured Data)
- `users` - User profiles
- `satellite_images` - Satellite imagery metadata
- `radar_data` - Radar data storage
- `ai_predictions` - AI model outputs
- `reports` - Generated reports

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user
- `PUT /api/auth/me` - Update user profile

### Ice Detection
- `POST /api/ice-detection/detect` - Detect subsurface ice
- `GET /api/ice-detection/predictions` - Get all predictions
- `POST /api/ice-detection/analyze` - AI ice analysis
- `POST /api/ice-detection/upload-radar` - Upload radar data
- `GET /api/ice-detection/probability-map` - Get ice probability map

### Landing Sites
- `GET /api/landing-sites/sites` - Get landing sites
- `POST /api/landing-sites/analyze` - Analyze landing sites
- `GET /api/landing-sites/sites/{id}/shap` - Get SHAP explanation
- `POST /api/landing-sites/sites/{id}/recommend` - Recommend site
- `GET /api/landing-sites/compare` - Compare sites

### Rover Planning
- `POST /api/rover-planning/plan` - Plan rover path
- `GET /api/rover-planning/paths` - Get all paths
- `POST /api/rover-planning/simulate` - Simulate traverse
- `POST /api/rover-planning/optimize` - Optimize path

### Hazard Detection
- `POST /api/hazard-detection/detect` - Detect hazards
- `GET /api/hazard-detection/hazards` - Get all hazards
- `POST /api/hazard-detection/analyze` - Analyze hazard
- `POST /api/hazard-detection/upload-image` - Upload hazard image
- `GET /api/hazard-detection/risk-map` - Get risk map

### Datasets
- `GET /api/datasets/datasets` - Get all datasets
- `POST /api/datasets/upload` - Upload dataset
- `GET /api/datasets/fetch/isro` - Fetch ISRO data
- `GET /api/datasets/fetch/nasa` - Fetch NASA data
- `GET /api/datasets/statistics` - Get statistics

### AI Assistant
- `POST /api/ai-assistant/chat` - Chat with AI
- `POST /api/ai-assistant/explain` - Explain prediction
- `GET /api/ai-assistant/knowledge` - Get knowledge base
- `POST /api/ai-assistant/report` - Generate report

### Mission Control
- `GET /api/mission-control/status` - Get mission status
- `POST /api/mission-control/command` - Send command
- `GET /api/mission-control/logs` - Get mission logs
- `GET /api/mission-control/timeline` - Get timeline
- `POST /api/mission-control/simulate` - Simulate mission

### Reports
- `POST /api/reports/generate` - Generate report
- `GET /api/reports/reports/{id}` - Get report
- `GET /api/reports/reports/{id}/download` - Download report
- `GET /api/reports/templates` - Get templates

### Visualization
- `POST /api/visualization/generate` - Generate visualization
- `GET /api/visualization/3d-moon` - Get 3D moon data
- `GET /api/visualization/terrain` - Get terrain data
- `GET /api/visualization/ice-heatmap` - Get ice heatmap
- `GET /api/visualization/layers` - Get available layers

## 🔐 Security

- JWT Authentication
- OAuth 2.0 support
- Role-Based Access Control (RBAC)
- AES-256 Encryption
- HTTPS/TLS
- Secure File Upload
- Dataset Versioning
- Audit Logs
- API Rate Limiting
- Backup & Recovery

## 📈 Expected Outputs

- Ice Probability Score (0–100%)
- Ice Distribution Map
- Estimated Ice Depth
- Landing Suitability Score
- Hazard Risk Score
- Optimal Landing Site
- Autonomous Rover Traverse Path
- Mission Success Probability
- Explainable AI Report
- 3D Lunar Visualization
- Downloadable Scientific Report (PDF/CSV)

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📝 Development

### Backend Development
```bash
cd backend
uvicorn main:app --reload
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Code Style
- Backend: PEP 8, Black formatting
- Frontend: ESLint, Prettier

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- ISRO for Chandrayaan-2 data
- NASA for LROC and LOLA data
- USGS for lunar GIS data
- Open source AI/ML community

## 📞 Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ for lunar exploration**
