async function predictChurn(){

  const data = {
    tenure: parseFloat(document.getElementById("tenure").value),
    MonthlyCharges: parseFloat(document.getElementById("MonthlyCharges").value),
    Contract: document.getElementById("Contract").value,
    InternetService: document.getElementById("InternetService").value,
    PaymentMethod: document.getElementById("PaymentMethod").value,
    PaperlessBilling: document.getElementById("PaperlessBilling").value,
    TechSupport: document.getElementById("TechSupport").value,
    OnlineSecurity: document.getElementById("OnlineSecurity").value
  };

  try{

    const response = await fetch("http://127.0.0.1:8000/predict",{
        method:"post",
        headers: { "Content-Type": "application/json" },
        body:JSON.stringify(data)
    });

    const result = await response.json()
    console.log(response.json())
    document.getElementById("result").innerHTML =  `
    <h3> Prediction:${result.prediction}</h3>
    <h3>Probablity:${result.probablity.toFixed(3)}</h3>`;



  }catch(error){
    document.getElementById("result").innerHTML = `<p style = "color : red;">Error:${error} </p>`
  }




}