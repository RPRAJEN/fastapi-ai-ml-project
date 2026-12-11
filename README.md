How the complete execution happens
This is the actual sequence:
1.Download Python
  Open your browser.
  Visit the official website:
  Download Python – Official Website
  double click the downloaded file
  click install now
  wait untill installation xomplete
2.verify python installation
   open command promptrun below command
   python --version
   it's ahows Python 3.13.x.
3. install fast api application 
    open command run below command
    pip install fastapi uvicorn
4. runs pip install -r requirements.txt
5. run Fast API application by using command uvicorn main:app --reload
6. open swagger URL http://localhost:8000/docs
7. to create sample data need to run /generate_data end point it will create csv file
8. Run train_model.py.
    The trained model is saved  to delivery_model.pkl.
9. The model predicts the delivery time to verify runs /predict endpoint
10. FastAPI returns the prediction as JSON.
11. to check all api status success or failure we need to run the command python -m pytest -v
