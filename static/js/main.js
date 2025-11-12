document.addEventListener('DOMContentLoaded', () => {
    console.log('Crop Recommendation System loaded');
    // Placeholder chart (replace data with actual model probabilities if available)
    const ctx = document.getElementById('cropChart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Rice', 'Wheat', 'Maize'],
            datasets: [{
                label: 'Crop Suitability',
                data: [90, 80, 70], // Replace with real data if available
                backgroundColor: ['#3498db', '#2ecc71', '#e74c3c'],
                borderColor: ['#2980b9', '#27ae60', '#c0392b'],
                borderWidth: 1
            }]
        },
        options: {
            scales: {
                y: { beginAtZero: true, max: 100 }
            }
        }
    });
});