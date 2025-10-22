FROM python:3.12.12-slim-trixie
WORKDIR /myProg
COPY ./task_2.py requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
RUN mkdir /bachynskyi
CMD ["python", "task_2.py"]