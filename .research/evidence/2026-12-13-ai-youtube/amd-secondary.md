# AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP - Phoronix
URL: https://phoronix.com/news/AMD-MOAT-AI-Porting-CUDA-Code
Published: 2026-12-11
Author: Michael Larabel in AMD on

AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP - Phoronix

# AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP

Written by Michael Larabel in AMD on 11 December 2026 at 11:20 AM EST. 14 Comments

 AMD published an interesting blog post today on one of their newer software projects this year MOAT, which is short for Migration Orchestration via Automated Translation. AMD's MOAT is using AI agents for automating the porting of NVIDIA CUDA programs over to the ROCm/HIP compute stack for execution on Radeon and Instinct hardware. As of the end of November, MOAT has completed porting of 127 programs from using CUDA to HIP. There are 119 upstream pull requests opened as a result and so far 38 of them have been merged to the respective upstream programs. MOAT has been used in the ROCm/HIP porting of K2, COLMAP, ALIEN, IBM Aihwkit, PyTorch3D, and the recent HIP backend in TornadoVM. 

 MOAT has consumed around 111 million tokens so far in the process and screening more than 500 candidate repositories. Those wishing to learn more how MOAT works or to try out MOAT for yourself can find all the details on the AMD ROCm blog. The MOAT code is open-source under an MIT license on GitHub.