class BitcoinDashboard {
    constructor() {
        this.init();
    }

    init() {
        this.setupNavigation();
        this.createCharts();
    }

    setupNavigation() {
        const links = document.querySelectorAll('.nav-link');
        const sections = document.querySelectorAll('.section');

        links.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                
                // Remove active classes
                links.forEach(l => l.classList.remove('active'));
                sections.forEach(s => s.classList.remove('active'));
                
                // Add active to clicked
                link.classList.add('active');
                
                // Show section
                const target = link.getAttribute('href').substring(1);
                document.getElementById(target).classList.add('active');
            });
        });
    }

    createCharts() {
        this.createSentimentChart();
        this.createSentimentDistribution();
    }

    createSentimentChart() {
        const ctx = document.getElementById('sentimentChart');
        if (!ctx) return;

        const labels = this.generateDates(30);
        const data = this.generateSentimentData(30);

        new Chart(ctx, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Fear & Greed Index',
                    data: data,
                    borderColor: '#f7931a',
                    backgroundColor: 'rgba(247, 147, 26, 0.1)',
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        labels: { color: '#e2e8f0' }
                    }
                },
                scales: {
                    x: {
                        ticks: { color: '#94a3b8' },
                        grid: { color: '#4a5568' }
                    },
                    y: {
                        ticks: { color: '#94a3b8' },
                        grid: { color: '#4a5568' },
                        min: 0,
                        max: 100
                    }
                }
            }
        });
    }

    createSentimentDistribution() {
        const ctx = document.getElementById('sentimentDistribution');
        if (!ctx) return;

        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Extreme Fear', 'Fear', 'Greed', 'Extreme Greed'],
                datasets: [{
                    data: [15, 35, 40, 10],
                    backgroundColor: ['#ef4444', '#f97316', '#eab308', '#22c55e']
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        labels: { color: '#e2e8f0' },
                        position: 'bottom'
                    }
                }
            }
        });
    }

    generateDates(days) {
        const dates = [];
        const today = new Date();
        for (let i = days - 1; i >= 0; i--) {
            const date = new Date(today);
            date.setDate(date.getDate() - i);
            dates.push(date.toLocaleDateString());
        }
        return dates;
    }

    generateSentimentData(days) {
        const data = [];
        for (let i = 0; i < days; i++) {
            const base = 50 + Math.sin(i / 5) * 20;
            const noise = (Math.random() - 0.5) * 30;
            data.push(Math.max(0, Math.min(100, base + noise)));
        }
        return data;
    }
}

document.addEventListener('DOMContentLoaded', () => {
    new BitcoinDashboard();
});
