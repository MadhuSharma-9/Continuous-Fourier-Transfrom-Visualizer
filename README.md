# 🎶 Continuous Fourier Transform Visualizer (CFT-Visualizer)

This project is a hands-on implementation of the **Continuous Fourier Transform (CFT)** using numerical integration — **without using pre-built FFT libraries**. It visualizes how a complex signal (time domain) is decomposed into its frequency components (frequency domain).

## ✨ Project Objective

- To understand the **core mathematics of Continuous Fourier Transform (CFT)**.
- To manually compute the CFT using code (Riemann sum approximation).
- To visualize the **frequency spectrum of a manually created signal**.
- Build a foundation for analyzing **real audio/music signals** in the frequency domain.

## 📊 Project Flow

1. **Generate a Composite Signal**:
   - Combine multiple sine waves (e.g., 5Hz, 10Hz, 20Hz) to create a time-domain signal.
2. **Compute Continuous Fourier Transform (CFT)**:
   - Implement numerical approximation of CFT using complex exponentials and integration.
3. **Visualize**:
   - Plot the signal in **time domain**.
   - Plot the computed **frequency spectrum (magnitude)**.

## 🧮 Core Formula Used

\[
F(ω) = \int_{-\infty}^{\infty} f(t) \cdot e^{-iωt} dt
\]

Since we can't integrate to infinity in code, we simulate continuity by:
- Using a **large enough time window**.
- Performing a **dense Riemann sum approximation**.

## 🗂️ Project Structure
