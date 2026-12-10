How the complete execution happens
This is the actual sequence:
1. You collect delivery data and save it in CSV.
2. Run train_model.py.
3. Python trains the ML model.
4. The trained model is saved as delivery_model.pkl.
5. Start FastAPI using Uvicorn.
6. FastAPI loads delivery_model.pkl.
7. ReactJS or another client sends delivery information.
8. FastAPI sends the information to the ML model.
9. The model predicts the delivery time.
10. FastAPI returns the prediction as JSON.
