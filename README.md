How the complete execution happens
This is the actual sequence:
1. install fast api application using the command pip install fastapi uvicorn
2. runs pip install -r requirements.txt
3. run Fast API application by using command uvicorn main:app --reload
4. open swagger URL http://localhost:8000/docs
5. to create sample data need to run /generate_data end point it will create csv file
6. Run train_model.py.
7. Python trains the ML model.
8. The trained model is saved as delivery_model.pkl.
9.  FastAPI loads delivery_model.pkl.
10. FastAPI sends the information to the ML model.
12. The model predicts the delivery time to verify runs /predict endpoint
13. FastAPI returns the prediction as JSON.
14. to check all api status success or failure we need to run the command python -m pytest -v
