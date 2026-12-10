How the complete execution happens
This is the actual sequence:
1. pip install -r requirements.txt
2. You collect delivery data and save it in CSV.
3. Run train_model.py.
4. Python trains the ML model.
5. The trained model is saved as delivery_model.pkl.
6. Start FastAPI using Uvicorn.
7. FastAPI loads delivery_model.pkl.
8. ReactJS or another client sends delivery information.
9. FastAPI sends the information to the ML model.
10. The model predicts the delivery time.
11. FastAPI returns the prediction as JSON.
