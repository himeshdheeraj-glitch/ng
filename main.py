from fastapi import FastAPI
import json

app = FastAPI()


# Get all cars
@app.get("/cars")
def get_all_cars():
    with open("cars.json", "r") as file:
        data = json.load(file)
    return data


# Get a single car by ID
@app.get("/cars/{car_id}")
def get_car(car_id: int):
    with open("cars.json", "r") as file:
        data = json.load(file)

    for car in data:
        if car["id"] == car_id:
            return car

    return {"message": "Car not found"}


# Add a new car
@app.post("/cars")
def add_car(car: dict):
    with open("cars.json", "r") as file:
        data = json.load(file)

    data.append(car)

    with open("cars.json", "w") as file:
        json.dump(data, file, indent=5)

    return {"message": "New car added"}


# Update car details
@app.put("/cars/{car_id}")
def update_car(car_id: int, updated_car: dict):
    with open("cars.json", "r") as file:
        data = json.load(file)

    for car in data:
        if car["id"] == car_id:
            car["car_name"] = updated_car.get("car_name", car["car_name"])
            car["Engine_used"] = updated_car.get("Engine_used", car["Engine_used"])
            car["Cost"] = updated_car.get("Cost", car["Cost"])

            with open("cars.json", "w") as file:
                json.dump(data, file, indent=5)

            return {"message": "Car updated"}

    return {"message": "Car not found"}


# Delete a car
@app.delete("/cars/{car_id}")
def delete_car(car_id: int):
    with open("cars.json", "r") as file:
        data = json.load(file)

    for car in data:
        if car["id"] == car_id:
            data.remove(car)

            with open("cars.json", "w") as file:
                json.dump(data, file, indent=5)

            return {"message": "Car deleted"}

    return {"message": "Car not found"}