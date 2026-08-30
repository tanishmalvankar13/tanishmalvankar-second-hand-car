
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<title>Smart Car Valuation</title>

<style>

* {
    box-sizing: border-box;
}

body {

    margin: 0;

    font-family:
    -apple-system,
    BlinkMacSystemFont,
    "Segoe UI",
    Roboto,
    Arial,
    sans-serif;

    background:
    linear-gradient(
        135deg,
        #f5f7fb,
        #eef2f7
    );

    color: #172033;

}

.header {

    background: #172033;

    color: white;

    padding: 24px 8%;

    border-bottom:
    4px solid #2563eb;

}

.header h1 {

    margin: 0;

    font-size: 30px;

    font-weight: 700;

    letter-spacing: -0.5px;

}

.header p {

    margin: 7px 0 0;

    color: #cbd5e1;

    font-size: 15px;

}

.container {

    max-width: 1050px;

    margin: 45px auto;

    padding: 0 25px;

}

.card {

    background: white;

    border-radius: 16px;

    padding: 32px;

    box-shadow:
    0 10px 35px rgba(15, 23, 42, 0.08);

    border:
    1px solid #e5e7eb;

}

.section-title {

    font-size: 22px;

    font-weight: 700;

    margin-bottom: 8px;

}

.section-description {

    color: #64748b;

    margin-bottom: 28px;

    font-size: 14px;

}

label {

    display: block;

    font-size: 14px;

    font-weight: 600;

    margin-bottom: 9px;

    color: #334155;

}

select {

    width: 100%;

    padding: 14px;

    border:
    1px solid #cbd5e1;

    border-radius: 9px;

    font-size: 15px;

    background: white;

    color: #172033;

    outline: none;

}

select:focus {

    border-color: #2563eb;

    box-shadow:
    0 0 0 3px rgba(37,99,235,0.12);

}

.button {

    margin-top: 25px;

    width: 100%;

    padding: 15px;

    border: none;

    border-radius: 9px;

    background: #2563eb;

    color: white;

    font-size: 16px;

    font-weight: 650;

    cursor: pointer;

}

.button:hover {

    background: #1d4ed8;

}

.vehicle-card {

    margin-top: 25px;

    background: #f8fafc;

    border:
    1px solid #e2e8f0;

    border-radius: 12px;

    padding: 22px;

}

.vehicle-grid {

    display: grid;

    grid-template-columns:
    repeat(3, 1fr);

    gap: 18px;

}

.detail {

    padding: 12px;

    background: white;

    border-radius: 8px;

    border:
    1px solid #e2e8f0;

}

.detail-title {

    font-size: 12px;

    color: #64748b;

    margin-bottom: 5px;

}

.detail-value {

    font-size: 15px;

    font-weight: 600;

}

.result {

    margin-top: 30px;

    padding: 32px;

    text-align: center;

    border-radius: 14px;

    background: #172033;

    color: white;

}

.result-label {

    font-size: 14px;

    color: #cbd5e1;

}

.price {

    font-size: 42px;

    font-weight: 750;

    margin: 8px 0 20px;

}

.category {

    display: inline-block;

    padding: 9px 18px;

    border-radius: 30px;

    background: #2563eb;

    font-size: 14px;

    font-weight: 650;

}

.note {

    margin-top: 15px;

    font-size: 12px;

    color: #94a3b8;

}

.footer {

    text-align: center;

    margin: 30px;

    color: #64748b;

    font-size: 12px;

}

@media(max-width: 750px) {

    .vehicle-grid {

        grid-template-columns:
        repeat(2, 1fr);

    }

}

@media(max-width: 500px) {

    .vehicle-grid {

        grid-template-columns: 1fr;

    }

    .header {

        padding: 20px;

    }

}

</style>

</head>


<body>


<div class="header">

    <h1>Smart Car Valuation</h1>

    <p>
        Data-driven used car price estimation
    </p>

</div>


<div class="container">


<div class="card">

    <div class="section-title">
        Vehicle Selection
    </div>

    <div class="section-description">
        Select a vehicle from the available dataset.
        Vehicle details are automatically retrieved.
    </div>


    <form method="POST">

        <label>
            Select Vehicle
        </label>

        <select name="vehicle_index" required>

            {% for label, index in car_options.items() %}

                <option
                    value="{{ index }}"
                    {% if selected_index == index %}
                    selected
                    {% endif %}
                >

                    {{ label }}

                </option>

            {% endfor %}

        </select>


        <button class="button"
                type="submit">

            Estimate Selling Price

        </button>

    </form>


    {% if selected_vehicle %}

    <div class="vehicle-card">

        <div class="section-title">
            Vehicle Details
        </div>

        <br>

        <div class="vehicle-grid">

            <div class="detail">
                <div class="detail-title">
                    Car
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.car_name }}
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Brand
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.brand }}
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Model
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.model }}
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Fuel
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.fuel_type }}
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Transmission
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.transmission_type }}
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Vehicle Age
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.vehicle_age }} years
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Kilometres Driven
                </div>
                <div class="detail-value">
                    {{ "{:,.0f}".format(selected_vehicle.km_driven) }} km
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Engine
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.engine }} cc
                </div>
            </div>

            <div class="detail">
                <div class="detail-title">
                    Seats
                </div>
                <div class="detail-value">
                    {{ selected_vehicle.seater }}
                </div>
            </div>

        </div>

    </div>


    <div class="result">

        <div class="result-label">
            Recommended Selling Price
        </div>

        <div class="price">
            ₹ {{ "{:,.0f}".format(predicted_price) }}
        </div>

        <div class="category">

            {{ category }}

        </div>

        <div class="note">
            Estimated using the trained Random Forest
            regression model.
        </div>

    </div>

    {% endif %}


</div>


<div class="footer">

    Smart Car Valuation System
    | Tanish Malvankar

</div>


</div>

</body>

</html>
