# veydaszninks-backend
This is the backend for the Veydaszninks online tattoo shop, built using Django and PostgreSQL.

## Project Structure
The project is organized into several apps, each responsible for different functionalities:

- **apps/artists**: Manages artist profiles, including their portfolios and details.
- **apps/bookings**: Handles appointment bookings and related functionalities.
- **apps/portfolio**: Manages the tattoo design portfolio, showcasing available designs.

## Setup Instructions
1. **Clone the repository**:
   ```
   git clone https://github.com/btcveyda/veydaszninks.git
   cd veydaszninks-backend
   ```

2. **Create a virtual environment**:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Set up the database**:
   - Ensure PostgreSQL is installed and running.
   - Create a database for the project and update the `DATABASES` setting in `config/settings.py`.

5. **Run migrations**:
   ```
   python manage.py migrate
   ```

6. **Run the development server**:
   ```
   python manage.py runserver
   ```

## Features
- **Local Search Optimization**: The backend is designed to support local SEO strategies.
- **Artist Profiles**: Each artist has a dedicated profile with their portfolio.
- **Booking System**: Users can book appointments and manage their bookings.
- **Portfolio Management**: A comprehensive portfolio of tattoo designs is available for browsing.

## Environment Variables
Refer to the `.env.example` file for required environment variables and their descriptions.

## Docker Support
The project includes a `docker-compose.yml` file for easy deployment using Docker. To start the services, run:
```
docker-compose up
```

## Testing
Unit tests are included for each app. To run the tests, use:
```
python manage.py test
```

## License
This project is licensed under the MIT License. See the LICENSE file for details.