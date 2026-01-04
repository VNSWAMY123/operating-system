// Welcome Page Animation

class WelcomeAnimation {
    constructor(canvas) {
        this.canvas = canvas;
        this.ctx = canvas.getContext('2d');
        this.particles = [];
        this.waves = [];

        this.resize();
        this.init();
        this.animate();

        window.addEventListener('resize', () => this.resize());
    }

    resize() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
    }

    init() {
        // Create particles
        for (let i = 0; i < 50; i++) {
            this.particles.push({
                x: Math.random() * this.canvas.width,
                y: Math.random() * this.canvas.height,
                vx: (Math.random() - 0.5) * 0.3,
                vy: (Math.random() - 0.5) * 0.3,
                radius: Math.random() * 2 + 1,
                opacity: Math.random() * 0.5 + 0.2
            });
        }

        // Create waves
        for (let i = 0; i < 3; i++) {
            this.waves.push({
                y: this.canvas.height / 2 + i * 100,
                amplitude: 50 + i * 20,
                frequency: 0.01 - i * 0.002,
                phase: i * Math.PI / 3,
                speed: 0.02 + i * 0.01
            });
        }
    }

    drawParticles() {
        this.particles.forEach(p => {
            // Update position
            p.x += p.vx;
            p.y += p.vy;

            // Wrap around edges
            if (p.x < 0) p.x = this.canvas.width;
            if (p.x > this.canvas.width) p.x = 0;
            if (p.y < 0) p.y = this.canvas.height;
            if (p.y > this.canvas.height) p.y = 0;

            // Draw particle
            this.ctx.beginPath();
            this.ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            this.ctx.fillStyle = `rgba(0, 243, 255, ${p.opacity})`;
            this.ctx.fill();

            // Glow effect
            this.ctx.shadowBlur = 15;
            this.ctx.shadowColor = 'rgba(0, 243, 255, 0.5)';
            this.ctx.fill();
            this.ctx.shadowBlur = 0;
        });
    }

    drawWaves() {
        this.waves.forEach((wave, index) => {
            this.ctx.beginPath();
            this.ctx.moveTo(0, wave.y);

            for (let x = 0; x <= this.canvas.width; x += 5) {
                const y = wave.y + Math.sin(x * wave.frequency + wave.phase) * wave.amplitude;
                this.ctx.lineTo(x, y);
            }

            const gradient = this.ctx.createLinearGradient(0, 0, this.canvas.width, 0);
            gradient.addColorStop(0, `rgba(0, 243, 255, ${0.1 - index * 0.03})`);
            gradient.addColorStop(0.5, `rgba(123, 44, 191, ${0.1 - index * 0.03})`);
            gradient.addColorStop(1, `rgba(255, 0, 110, ${0.1 - index * 0.03})`);

            this.ctx.strokeStyle = gradient;
            this.ctx.lineWidth = 2;
            this.ctx.stroke();

            // Update phase for animation
            wave.phase += wave.speed;
        });
    }

    animate() {
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

        this.drawWaves();
        this.drawParticles();

        requestAnimationFrame(() => this.animate());
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    const canvas = document.getElementById('welcome-canvas');
    if (canvas) {
        new WelcomeAnimation(canvas);
    }
});
