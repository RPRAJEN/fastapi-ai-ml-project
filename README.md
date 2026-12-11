How the complete execution happens This is the actual sequence:

1. Download Python.
2. Open your browser.
3. Visit the official website:
4. [Download Python – Official Website.](https://www.python.org/downloads/?utm_source=chatgpt.com)
5. double click the downloaded file.
6. click install now.
7. wait untill installation complete.
8. To verify python installation open command prompt run below command
   python --version
   it's ahows Python 3.13.x.
9. to install fast api application run below command
    pip install fastapi uvicorn
10. run command "pip install -r requirements.txt".
11. run Fast API application by using command uvicorn main:app --reload.
12. open swagger URL http://localhost:8000/docs.
13. to create sample data need to run /generate_data end point it will create csv file.
14. Run command "python train_model.py"
   once executed the train_model.py trained model is saved  to delivery_model.pkl.
15. the model predicts the delivery time to excute end point POST method /predict endpoint.
16. FastAPI returns the prediction as JSON.
17. to check all api status success or failure we need to run the command python -m pytest -v
