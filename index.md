---
layout: homepage
---

## About Me

I am a robot learning researcher and PhD candidate interested in developing intelligent, adaptable robotic systems. My work focuses on **imitation learning**, **reinforcement learning**, and multimodal learning for real-world robotic manipulation.

I am particularly interested in connecting learning in simulation with reliable deployment on physical robots. I develop and evaluate control policies in both simulated and real-world environments, with an emphasis on robust behavior, dexterous manipulation, and learning from limited demonstrations and multimodal observations. I am also interested in generative approaches to robot learning and in adapting vision-language-action models to new tasks and robot platforms.

<details class="collapsible-section">
<summary>Work Experience</summary>
<div markdown="1">

### Robot Learning Researcher
**National Center for Tumour Diseases Dresden · 2022–Present**

- Develop robot-learning methods for complex manipulation, focusing on imitation learning, reinforcement learning, multimodal policies, generative action modeling, and evaluation in simulation and on physical hardware.
- Co-developed data-efficient mixture-of-experts policies for long-horizon bowel grasping and retraction in a surgical robotics setting. This research explored supervised phase-based routing and unsupervised latent-aligned skill discovery, resulting in publications at the leading robotics conferences **RSS 2026** and **IROS 2026**.
- Co-designed an open-source research platform for autonomous laparoscopic robotics using UR5e and Franka Emika manipulators. Designed its robot-agnostic analytical Remote Center of Motion controller and contributed to the ROS-based teleoperation, stereo vision, demonstration recording, and policy-deployment infrastructure.
- Validated the research platform across surgical phantom, ex vivo, and in vivo porcine experiments, demonstrating sub-millimeter Remote Center of Motion accuracy and motion quality comparable to established surgical robotics benchmarks. This work resulted in an **IROS 2026** publication.
- Co-supervised a vision-based reinforcement-learning master’s thesis on deformable-object manipulation, using PPO and NVIDIA Isaac Lab to train and evaluate policies from RGB observations under camera and lighting variations.
- Co-built the robotic infrastructure used by the NCT Dresden team to collect more than 150 synchronized in vivo demonstrations of endoscope guidance and tissue manipulation. These demonstrations were contributed to **NVIDIA’s Open-H-Embodiment initiative**, a large-scale, cross-embodiment dataset for training foundation models in medical robotics.
- Co-designed robot-control, synchronization, and multimodal data-collection pipelines combining visual observations, robot states, and force measurements for surgical manipulation experiments.
- Investigate multimodal behavioral cloning, diffusion and flow-matching policies, VLA adaptation, and the relationship between model scale, task complexity, demonstration quality, and policy performance across **LIBERO, Meta-World, and LIBERO-Plus**.
- Proposed and supervised or co-supervised four master’s theses spanning vision-based reinforcement learning, imitation learning on physical hardware, VLA fine-tuning for contact-rich manipulation, and offline reinforcement learning for collaborative pick-and-place with two Franka Emika robots in NVIDIA Isaac Sim.

### Computer Vision Research Assistant
**Technical University of Dresden · 2021–2022**

- Trained 3D convolutional neural networks to segment vascular structures in volumetric CT scans of plants.
- Developed supporting image-processing algorithms using PyTorch and optimized application code for 3D analysis.

### Data Scientist
**SimMachines · 2018–2021**

- Developed machine-learning solutions using data mining, feature engineering, and model optimization for business applications.
- Automated data-preprocessing pipelines used for model development and evaluation.

</div>
</details>

<details class="collapsible-section">
<summary>Internship</summary>
<div markdown="1">

### Research Intern
**Integrated Group for Engineering Research, Universidade da Coruña · A Coruña, Spain · Feb. 2018–Jul. 2018**

- Developed deep regression models for a cognitive robotics system that learned continuously from sequential robot-interaction data.
- Explored and evaluated online learning strategies for improving model performance under limited data and computational resources.
- Completed the work as part of a Horizon 2020 subproject, resulting in a publication at the **2019 IEEE International Work Conference on Bioinspired Intelligence (IWOBI)**.

</div>
</details>

<details class="collapsible-section">
<summary>Education</summary>
<div markdown="1">

- **PhD Candidate, Imitation Learning for Surgical Robotics**, Technical University of Dresden, 2022–2026
- **MSc, Computational Modeling and Simulation**, Technical University of Dresden, 2019–2021
- **BSc, Computer Science and Software Engineering**, Costa Rica Institute of Technology, 2014–2018

</div>
</details>

<details class="collapsible-section">
<summary>Summer Schools</summary>
<div markdown="1">

- **Mediterranean Machine Learning Summer School**, supported by Google DeepMind, 2025
- **Summer School in Surgical Robotics**, LIRMM, Montpellier, 2023
- **Summer School on Common Sense in Surgical Robotics**, Altair Robotics Laboratory, Verona, 2022

</div>
</details>

<details class="collapsible-section">
<summary>Selected Publications</summary>
<div>
{% include_relative _includes/publications.md %}
</div>
</details>

<details class="collapsible-section">
<summary>Other Projects</summary>
<div markdown="1">
{% include_relative _includes/projects.md %}
</div>
</details>
