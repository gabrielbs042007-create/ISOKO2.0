const ctx = document.getElementById("venteSemaine");

ctx.style.backgroundColor = "rgba(255, 255, 255, 0.8)";
new Chart(ctx, {
  type: "line",
  data: {
    labels: ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"],
    datasets: [{
        label: "Ventes de la semaine",
        data: [12, 19, 3, 5, 2, 3, 7],
        backgroundColor: "rgba(75, 192, 192, 0.2)",
        borderColor: "rgba(75, 192, 192, 1)",
        borderWidth: 1
      }]
  },
    options: {
        responsive: true
    }
});