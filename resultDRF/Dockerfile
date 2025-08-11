FROM python:3.6.3
WORKDIR /myappDRF

COPY  requirements.txt  .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "myappDRF.wsgi:application"]