// Chart.js configuration with universal colors that look good on both themes
window.chartsInitialized = false;

document.addEventListener('DOMContentLoaded', function() {
    
    // Store chart instances globally
    window.chartInstances = [];

    // Universal colors that work on both light and dark backgrounds
    const universalColors = {
        // Text colors - dark enough for light mode, light enough for dark mode
        textColor: '#4a5568',  // A medium-dark gray that's visible on both
        titleColor: '#2c3e50',  // Deep blue-gray that stands out
        axisLabelColor: '#4a5568', // Consistent with main text
        
        // Grid and border colors
        gridColor: 'rgba(74, 85, 104, 0.15)', // Subtle on both themes
        tooltipBg: 'rgba(255, 255, 255, 0.95)', // White with opacity
        tooltipBorder: '#4299e1', // Medium blue that works everywhere
        
        // Chart elements
        pointColor: '#4299e1', // Medium blue
        borderColor: '#4299e1', // Matching point color
        
        // Series colors (keep these vibrant)
        chartColors: [
            '#4299e1', // Blue
            '#48bb78', // Green
            '#ed8936', // Orange
            '#9f7aea', // Purple
            '#f56565', // Red
            '#38b2ac', // Teal
            '#ed64a6', // Pink
            '#667eea'  // Indigo
        ]
    };

    // Function to get chart options with universal colors
    function getPieChartOptions() {
        // Disable animations during initial load in dark mode to prevent stuttering
        const isDarkMode = document.body.classList.contains('dark-mode');
        const isInitialLoad = !window.chartsInitialized;
        
        return {
            responsive: true,
            maintainAspectRatio: false,
            animation: isInitialLoad && isDarkMode ? {
                duration: 0  // Skip animation on initial dark mode load
            } : {
                duration: 750,
                easing: 'easeInOutQuad',
                animateRotate: true,
                animateScale: false
            },
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        color: universalColors.textColor,
                        font: {
                            size: 12,
                            weight: '600',
                            family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                        },
                        padding: 15,
                        usePointStyle: true,
                        pointStyle: 'circle'
                    }
                },
                title: {
                    display: true,
                    text: 'Spending by Category',
                    color: universalColors.titleColor,
                    font: {
                        size: 16,
                        weight: '700',
                        family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                    },
                    padding: {
                        top: 10,
                        bottom: 20
                    }
                },
                tooltip: {
                    backgroundColor: universalColors.tooltipBg,
                    titleColor: universalColors.titleColor,
                    titleFont: {
                        weight: '700',
                        size: 14,
                        family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                    },
                    bodyColor: universalColors.textColor,
                    bodyFont: {
                        weight: '600',
                        size: 13,
                        family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                    },
                    borderColor: universalColors.tooltipBorder,
                    borderWidth: 2,
                    padding: 10,
                    cornerRadius: 6,
                    displayColors: true,
                    boxPadding: 5,
                    shadowOffsetX: 2,
                    shadowOffsetY: 2,
                    shadowBlur: 8,
                    shadowColor: 'rgba(0, 0, 0, 0.1)'
                }
            }
        };
    }

    // Function to get line chart options with universal colors
    function getLineChartOptions() {
        // Disable animations during initial load in dark mode to prevent stuttering
        const isDarkMode = document.body.classList.contains('dark-mode');
        const isInitialLoad = !window.chartsInitialized;
        
        return {
            responsive: true,
            maintainAspectRatio: false,
            animation: isInitialLoad && isDarkMode ? {
                duration: 0  // Skip animation on initial dark mode load
            } : {
                duration: 750,
                easing: 'easeInOutQuad'
            },
            plugins: {
                legend: {
                    display: false
                },
                title: {
                    display: true,
                    text: 'Spending Trends (Last 6 Months)',
                    color: universalColors.titleColor,
                    font: {
                        size: 16,
                        weight: '700',
                        family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                    },
                    padding: {
                        top: 10,
                        bottom: 20
                    }
                },
                tooltip: {
                    backgroundColor: universalColors.tooltipBg,
                    titleColor: universalColors.titleColor,
                    titleFont: {
                        weight: '700',
                        size: 14,
                        family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                    },
                    bodyColor: universalColors.textColor,
                    bodyFont: {
                        weight: '600',
                        size: 13,
                        family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                    },
                    borderColor: universalColors.tooltipBorder,
                    borderWidth: 2,
                    padding: 10,
                    cornerRadius: 6
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: universalColors.gridColor,
                        drawBorder: true,
                        borderDash: [5, 5]
                    },
                    ticks: {
                        callback: function(value) {
                            return '₹' + value;
                        },
                        color: universalColors.axisLabelColor,
                        font: {
                            weight: '600',
                            size: 12,
                            family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                        }
                    },
                    title: {
                        display: true,
                        text: 'Amount (₹)',
                        color: universalColors.axisLabelColor,
                        font: {
                            weight: '600',
                            size: 12,
                            family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                        }
                    }
                },
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: universalColors.axisLabelColor,
                        font: {
                            weight: '600',
                            size: 12,
                            family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                        }
                    }
                }
            }
        };
    }

    // Function to initialize charts
    function initCharts() {
        // Pie Chart
        const pieCtx = document.getElementById('categoryPieChart');
        if (pieCtx) {
            // Get data from data attributes
            const labels = JSON.parse(pieCtx.dataset.labels || '[]');
            const values = JSON.parse(pieCtx.dataset.values || '[]');

            if (labels.length > 0 && values.length > 0) {
                // Destroy existing chart if it exists
                if (pieCtx.chart) {
                    pieCtx.chart.destroy();
                }
                
                const pieChart = new Chart(pieCtx, {
                    type: 'pie',
                    data: {
                        labels: labels,
                        datasets: [{
                            data: values,
                            backgroundColor: universalColors.chartColors,
                            borderColor: 'white',
                            borderWidth: 2,
                            hoverOffset: 8,
                            hoverBorderColor: universalColors.tooltipBorder,
                            hoverBorderWidth: 3
                        }]
                    },
                    options: getPieChartOptions()
                });
                pieCtx.chart = pieChart;
                window.chartInstances.push(pieChart);
            } else {
                pieCtx.parentNode.innerHTML = '<div class="alert alert-info text-center" style="color: #4a5568;">No category data available</div>';
            }
        }

        // Line Chart
        const lineCtx = document.getElementById('trendLineChart');
        if (lineCtx) {
            // Get data from data attributes
            const labels = JSON.parse(lineCtx.dataset.labels || '[]');
            const values = JSON.parse(lineCtx.dataset.values || '[]');

            if (labels.length > 0 && values.length > 0) {
                // Destroy existing chart if it exists
                if (lineCtx.chart) {
                    lineCtx.chart.destroy();
                }
                
                const lineChart = new Chart(lineCtx, {
                    type: 'line',
                    data: {
                        labels: labels,
                        datasets: [{
                            label: 'Monthly Spending',
                            data: values,
                            borderColor: universalColors.pointColor,
                            backgroundColor: 'rgba(66, 153, 225, 0.1)', // Light blue with opacity
                            tension: 0.1,
                            fill: true,
                            pointBackgroundColor: universalColors.pointColor,
                            pointBorderColor: 'white',
                            pointBorderWidth: 2,
                            pointRadius: 5,
                            pointHoverRadius: 8,
                            pointHoverBackgroundColor: universalColors.pointColor,
                            pointHoverBorderColor: 'white',
                            pointHoverBorderWidth: 3,
                            borderWidth: 3
                        }]
                    },
                    options: getLineChartOptions()
                });
                lineCtx.chart = lineChart;
                window.chartInstances.push(lineChart);
            } else {
                lineCtx.parentNode.innerHTML = '<div class="alert alert-info text-center" style="color: #4a5568;">No trend data available</div>';
            }
        }
        
        // Mark charts as initialized
        window.chartsInitialized = true;
    }

    // Theme toggle function - only toggles dark mode class
    window.toggleTheme = function() {
        // Toggle dark mode class
        document.body.classList.toggle('dark-mode');
        
        // Update button icon and text
        const btn = document.querySelector('.theme-toggle-btn');
        if (btn) {
            const icon = btn.querySelector('i');
            const text = btn.querySelector('span');
            
            if (document.body.classList.contains('dark-mode')) {
                icon.className = 'fas fa-sun';
                text.textContent = 'Light Mode';
                localStorage.setItem('theme', 'dark');
            } else {
                icon.className = 'fas fa-moon';
                text.textContent = 'Dark Mode';
                localStorage.setItem('theme', 'light');
            }
        }
        
        // Note: Charts don't need to be recreated because we're using universal colors!
        // The text colors remain the same and look good on both themes
    };

    // Initialize charts on page load
    initCharts();

    // Load saved theme
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-mode');
        const btn = document.querySelector('.theme-toggle-btn');
        if (btn) {
            const icon = btn.querySelector('i');
            const text = btn.querySelector('span');
            icon.className = 'fas fa-sun';
            text.textContent = 'Light Mode';
        }
    }
});