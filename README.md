How the complete execution happens
This is the actual sequence:
1. pip install -r requirements.txt
2. run Fast API application by using command uvicorn main:app --reload
3. open swagger URL http://localhost:8000/docs
4. to create sample data need to run /generate_data end point it will create csv file
5. Run train_model.py.
6. Python trains the ML model.
7. The trained model is saved as delivery_model.pkl.
8.  FastAPI loads delivery_model.pkl.
10. FastAPI sends the information to the ML model.
12. The model predicts the delivery time to verify runs /predict endpoint
13. FastAPI returns the prediction as JSON.
14. to check all api status success or failure we need to run the command python -m pytest -v
