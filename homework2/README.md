Ashley Grafner
02/20/2026
Homework 2 AdvSE
README.md file for HW2


# 1. Setup Instructions: Clone Repository

- git clone https://github.com/UCCS-CS4300-5300/agrafner.git
- cd ~/AdvSE/homeworks/homework2/movie_theater_booking

# 1.5 Dependencies you may need to install:
- pip install dj-database-url
- pip install djangorestframework

# 2. Create virtual env

- python3 -m venv myenv --system-site-packages
- source myenv/bin/activate

# 3. Run application locally

- python3 manage . py runserver 0.0.0.0:3000
   - Then click open in browser when the popup appears
<img width="2089" height="239" alt="image" src="https://github.com/user-attachments/assets/9a5adde1-4824-4b20-9698-3722b7c04e6e" />


# 4. Run tests
- python manage.py test

<img width="1114" height="192" alt="image" src="https://github.com/user-attachments/assets/ef49928d-ddd7-4a8e-af02-4036b8b275db" />

# 5. Deploy on render
1. Go to https://render.com/
2. Login with creditials
3. Go to Dashboard -> New -> Webservice
4. Use local branch or directly UCCS-CS4300-5300 / agrafner
5. Fill in with the following settings:
   - Name : movie-theater-booking
   - Repo: https://github.com/UCCS-CS4300-5300/agrafner
   - Root Directory: homework2/movie_theater_booking
   - Build command: pip install -r requirements.txt
   - Start command: gunicorn movie_theater_booking.wsgi
6. Then click Manual Deploy -> Deploy Latest Commit
7. Then click the http that is deployed which in my case was: https://movie-theater-booking-5h9o.onrender.com/
   - If manual deploying again it might be a diffrent url that this but similar
<img width="2272" height="332" alt="image" src="https://github.com/user-attachments/assets/b2ffa2fc-35aa-4b39-aeb0-da774d5943d5" />
<img width="2208" height="286" alt="image" src="https://github.com/user-attachments/assets/263886e6-30a0-4c77-832d-efe119d77610" />

# Sources Utlized to write code, deploy to render, and info about testing
- https://docs.djangoproject.com/en/6.0/intro/tutorial01/
- Example of a movie listing template (movie_list.html) inside of the Homework 2 documentation
- https://behave-django.readthedocs.io/en/stable/
- https://render.com/docs/deploy-django
- https://docs.djangoproject.com/en/6.0/topics/testing/
- https://docs.djangoproject.com/en/6.0/

# NOTE: Use of AI was used in coming up with ideas for the html elements for the following files:
AI was used specfically for styling choices and NOT generation of full code.
All 4 of these html files are based on the example given in the Homework 2 documenation but use minimal AI in terms of style:
- base.html, booking_history.html, movie_list.html, seat_booking.html

