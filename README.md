How the complete execution happens

This is the actual sequence:
Download Python
Open your browser.
Visit the official website:
Download Python – Official Website
double click the downloaded file
click install now
wait untill installation xomplete
To verify python installation open command prompt run below command
   python --version
   it's ahows Python 3.13.x.
to install fast api application run below command
    pip install fastapi uvicorn
run command "pip install -r requirements.txt"
run Fast API application by using command uvicorn main:app --reload
open swagger URL http://localhost:8000/docs
to create sample data need to run /generate_data end point it will create csv file
Run command "python train_model.py"
once executed the train_model.py trained model is saved  to delivery_model.pkl.
open swagger url http://localhost:8000/docs
he model predicts the delivery time to excute end point POST method /predict endpoint
FastAPI returns the prediction as JSON.
to check all api status success or failure we need to run the command python -m pytest -v
