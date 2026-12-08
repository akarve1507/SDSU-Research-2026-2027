# 01. The stochastic temperature model (equations)

All equations use $t$ in **days**. Time $t=0$ is 1 January 2022.

## 1. Notation

$$
\theta_m(t)=\frac{2\pi}{\tau_m}(t+\phi_m),\qquad
\theta_d(t)=\frac{2\pi}{\tau_d}(t+\phi_d),\qquad
\tau_m=365,\ \tau_d=1,\qquad \omega_m=\frac{2\pi}{365},\ \omega_d=2\pi .
$$

## 2. The model

**Equation 1: Temperature model**
$$T(t)=T_m+A(t)+B(t)$$
Temperature = mean $T_m$ + seasonal part $A$ (summer/winter) + diurnal part $B$ (day/night).

**Equation 2: The two parts**
$$A(t)=\varepsilon_m(t)\sin\theta_m(t),\qquad B(t)=\varepsilon_d(t)\sin\theta_d(t)$$
$\varepsilon_m,\varepsilon_d$ are the sizes (amplitudes) of the waves.

**Equation 3: Mean-reverting amplitudes**
$$d\varepsilon_m=r_m(\bar\varepsilon_m-\varepsilon_m)\,dt,\qquad d\varepsilon_d=r_d(\bar\varepsilon_d-\varepsilon_d)\,dt$$
The sizes are always pulled back to their averages.

**Equation 4: Final stochastic equation for A (boxed, sin/cos form)**
$$dA=\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\frac{2\pi}{\tau_m}A\frac{\cos\theta_m}{\sin\theta_m}\Big]dt+\sigma_m\,dW_m$$

**Equation 5: Final stochastic equation for B**
$$dB=\Big[r_d\bar\varepsilon_d\sin\theta_d-r_dB+\frac{2\pi}{\tau_d}B\frac{\cos\theta_d}{\sin\theta_d}\Big]dt+\sigma_d\,dW_d$$

How 4 and 5 were obtained: product rule on $A=\varepsilon_m\sin\theta_m$, use Equation 3, replace $\varepsilon_m=A/\sin\theta_m$, add noise $\sigma\,dW$. The professor's final boxed version is in `notes/professor_handwritten/final_boxed_temperature_equations.png`.

## 3. Analytical solution

Write Eq. 4 as a linear SDE $dA=[a_m(t)A+b_m(t)]dt+\sigma_m dW_m$ with $a_m=-r_m+\omega_m\cot\theta_m$, $b_m=r_m\bar\varepsilon_m\sin\theta_m$; integrating factor $\Phi(t)=\sin\theta_m(t)\,e^{-r_mt}/\sin\theta_m(0)$.

**Equation 6: Solution for A**
$$A(t)=\sin\theta_m(t)\Big[\frac{A(0)}{\sin\theta_m(0)}e^{-r_mt}+\bar\varepsilon_m(1-e^{-r_mt})+\sigma_m\int_0^t\frac{e^{-r_m(t-s)}}{\sin\theta_m(s)}dW_m(s)\Big]$$
Valid between zeros of $\sin\theta_m$.

**Equation 7: Solution for B**
$$B(t)=\sin\theta_d(t)\Big[\frac{B(0)}{\sin\theta_d(0)}e^{-r_dt}+\bar\varepsilon_d(1-e^{-r_dt})+\sigma_d\int_0^t\frac{e^{-r_d(t-s)}}{\sin\theta_d(s)}dW_d(s)\Big]$$

**Equation 8: Mean (expected) temperature**
$$E[A(t)]=\sin\theta_m(t)\Big[\frac{A(0)}{\sin\theta_m(0)}e^{-r_mt}+\bar\varepsilon_m(1-e^{-r_mt})\Big]$$
$$E[T(t)]=T_{\det}(t)=T_m+\bar\varepsilon_m\sin\theta_m(t)+\bar\varepsilon_d\sin\theta_d(t)$$
(when the model starts on the average wave, or after a long time). This is the smooth Vaidya–Wang profile, the dashed "average curve" in plots.

## 4. Fitted average profile (Dhaka)

$$T_{\det}(t)=27.11+4.54\sin\!\Big(\tfrac{2\pi}{365}(t+268.40)\Big)+3.86\sin\!\big(2\pi(t+0.625)\big)$$

Parameter values and how they were found: `02_parameter_estimation_and_simulation.md`.
