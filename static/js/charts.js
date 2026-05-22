/**
 * RealEstate UZ — Chart.js konfiguratsiya
 * Barcha grafiklar uchun yordamchi funksiyalar
 */

// Ranglar
const COLORS = {
    primary: '#1a56db',
    primaryDark: '#0d3b8f',
    primaryLight: '#e8f0fe',
    success: '#10b981',
    danger: '#ef4444',
    warning: '#f59e0b',
    info: '#3b82f6',
    gray: '#94a3b8',
    // Taqqoslash uchun ranglar
    palette: [
        '#1a56db', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6',
        '#06b6d4', '#ec4899', '#14b8a6', '#f97316', '#6366f1',
        '#84cc16', '#d946ef', '#0ea5e9', '#22c55e'
    ]
};

// Umumiy Chart.js sozlamalari
Chart.defaults.font.family = "'Inter', sans-serif";
Chart.defaults.font.size = 13;
Chart.defaults.color = '#64748b';
Chart.defaults.plugins.legend.labels.usePointStyle = true;
Chart.defaults.plugins.legend.labels.padding = 20;

/**
 * Narx prognozi Line Chart
 */
function renderPredictionChart(canvasId, labels, priceData, totalData) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: '1 m² narxi (so\'m)',
                    data: priceData,
                    borderColor: COLORS.primary,
                    backgroundColor: 'rgba(26, 86, 219, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4,
                    pointBackgroundColor: COLORS.primary,
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2,
                    pointRadius: 5,
                    pointHoverRadius: 8,
                },
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                intersect: false,
                mode: 'index',
            },
            plugins: {
                legend: { display: true, position: 'top' },
                tooltip: {
                    backgroundColor: 'rgba(15, 23, 42, 0.9)',
                    titleFont: { weight: 'bold' },
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(ctx) {
                            return ctx.dataset.label + ': ' +
                                   new Intl.NumberFormat('uz-UZ').format(Math.round(ctx.parsed.y)) + ' so\'m';
                        }
                    }
                },
            },
            scales: {
                y: {
                    beginAtZero: false,
                    grid: { color: 'rgba(0,0,0,0.05)' },
                    ticks: {
                        callback: function(value) {
                            if (value >= 1000000) return (value / 1000000).toFixed(1) + ' mln';
                            return new Intl.NumberFormat('uz-UZ').format(value);
                        }
                    }
                },
                x: {
                    grid: { display: false },
                }
            },
            animation: {
                duration: 1500,
                easing: 'easeOutQuart',
            }
        }
    });
}

/**
 * Hududlar narx taqqoslash Bar Chart
 */
function renderCompareChart(canvasId, labels, prices) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const colors = labels.map((_, i) => COLORS.palette[i % COLORS.palette.length]);

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'O\'rtacha 1 m² narxi (so\'m)',
                data: prices,
                backgroundColor: colors.map(c => c + '33'),
                borderColor: colors,
                borderWidth: 2,
                borderRadius: 8,
                borderSkipped: false,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(15, 23, 42, 0.9)',
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(ctx) {
                            return new Intl.NumberFormat('uz-UZ').format(Math.round(ctx.parsed.y)) + ' so\'m';
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: 'rgba(0,0,0,0.05)' },
                    ticks: {
                        callback: function(value) {
                            return (value / 1000000).toFixed(1) + ' mln';
                        }
                    }
                },
                x: { grid: { display: false } }
            },
            animation: { duration: 1200, easing: 'easeOutQuart' }
        }
    });
}

/**
 * O'sish tezligi Horizontal Bar Chart
 */
function renderGrowthChart(canvasId, labels, rates) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const colors = rates.map(r => r > 8 ? COLORS.success : r > 5 ? COLORS.warning : COLORS.danger);

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Yillik o\'sish (%)',
                data: rates,
                backgroundColor: colors.map(c => c + '33'),
                borderColor: colors,
                borderWidth: 2,
                borderRadius: 6,
                borderSkipped: false,
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(15, 23, 42, 0.9)',
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(ctx) {
                            return ctx.parsed.x + '%';
                        }
                    }
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    grid: { color: 'rgba(0,0,0,0.05)' },
                    ticks: { callback: function(v) { return v + '%'; } }
                },
                y: { grid: { display: false } }
            },
            animation: { duration: 1200, easing: 'easeOutQuart' }
        }
    });
}

/**
 * Radar Chart — ko'p o'lchovli taqqoslash
 */
function renderRadarChart(canvasId, labels, datasets) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const chartDatasets = datasets.map((ds, i) => ({
        label: ds.label,
        data: ds.data,
        borderColor: COLORS.palette[i],
        backgroundColor: COLORS.palette[i] + '22',
        borderWidth: 2,
        pointBackgroundColor: COLORS.palette[i],
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
        pointRadius: 4,
    }));

    new Chart(ctx, {
        type: 'radar',
        data: {
            labels: labels,
            datasets: chartDatasets,
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                r: {
                    beginAtZero: true,
                    grid: { color: 'rgba(0,0,0,0.05)' },
                    pointLabels: { font: { size: 12 } },
                }
            },
            plugins: {
                legend: { position: 'bottom' },
            },
            animation: { duration: 1200 }
        }
    });
}

/**
 * Sonni animatsiya bilan ko'rsatish (count-up)
 */
function animateCountUp(element, target, duration) {
    duration = duration || 1500;
    var startTime = performance.now();

    function update(currentTime) {
        var elapsed = currentTime - startTime;
        var progress = Math.min(elapsed / duration, 1);
        var eased = 1 - Math.pow(1 - progress, 3);
        var current = Math.floor(eased * target);

        if (target >= 1000000) {
            element.textContent = (current / 1000000).toFixed(1) + ' mln';
        } else {
            element.textContent = new Intl.NumberFormat('uz-UZ').format(current);
        }

        if (progress < 1) requestAnimationFrame(update);
    }
    requestAnimationFrame(update);
}

// Sonli elementlarni animatsiya qilish
document.addEventListener('DOMContentLoaded', function() {
    var counters = document.querySelectorAll('[data-count]');
    var observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                var target = parseFloat(entry.target.dataset.count);
                animateCountUp(entry.target, target);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });

    counters.forEach(function(counter) { observer.observe(counter); });
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    var navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }
});
