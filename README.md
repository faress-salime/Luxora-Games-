# Luxora Apps

Luxora Apps - Official Website - Application Development Company

## Description

Luxora Apps is a startup application development company dedicated to creating innovative and magical applications. This is the official website frontend built with Flask.

## Features

- **Modern Design**: Gold-themed luxury design with smooth animations
- **Multi-language Support**: English, French, and Arabic translations
- **Responsive Layout**: Works on desktop and mobile devices
- **Authentication System**: User signup/login functionality
- **Contact Form**: Get in touch with the team
- **Support Page**: Ways to support the developer

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite
- **Styling**: Custom CSS with gold theme

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "luxora apps frontend"
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
```bash
# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the application:
```bash
python app.py
```

6. Open your browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
luxora apps frontend/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku deployment configuration
├── .env.sample        # Environment variables template
├── .gitignore         # Git ignore rules
├── README.md          # This file
├── static/
│   ├── css/
│   │   └── styles.css # Main stylesheet
│   ├── js/
│   │   ├── main.js    # Main JavaScript file
│   │   └── auth.js    # Authentication JavaScript
│   └── images/
│       └── logo.png   # Website logo
└── templates/
    ├── index.html     # Home page
    ├── about.html     # About page
    ├── our_apps.html  # Our Apps page
    ├── contact.html   # Contact page
    ├── support.html   # Support page
    └── signup.html    # Signup page
```

## Environment Variables

Copy `.env.sample` to `.env` and configure:

```env
SECRET_KEY=your-secret-key-here
```

## Deployment

### Heroku

1. Create a Heroku app:
```bash
heroku create your-app-name
```

2. Set environment variables:
```bash
heroku config:set SECRET_KEY=your-production-secret-key
```

3. Deploy:
```bash
git push heroku main
```

### Other Platforms

The app can be deployed to any platform that supports Python/Flask applications.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.

## Contact

- Email: luxoraapps@gmail.com
- Website: https://luxora-apps.herokuapp.com

## Acknowledgments

- Thanks to all supporters and contributors
- Inspired by modern web design trends
"# Luxora-Games-officiel-website" 
