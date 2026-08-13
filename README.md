# Roadmap: Real-Time Deepfake Detection and Stream Interception via Asymmetric Resource Allocation on Resource-Constrained Hardware

**Team of 3 | 18 Days to Initial Draft | All Resources 100% Free**

---

## Executive Summary

Your thesis tackles a critical gap: deepfake detection systems are either accurate (cloud-based, high-latency) or fast (edge-based, lower accuracy). The "asymmetric resource allocation" angle suggests you're proposing intelligent distribution of computational resources—heavy models where needed, lightweight processing where possible. This is timely and publishable.

**All recommended papers are completely free and accessible without university subscriptions.**

---

## Phase 1: Literature Survey (Days 1–5)

### Day 1–2: Foundational Deepfake Detection

**Core Reading (Free Access):**

| Paper | Link/Access | Key Contribution | Why It Matters |
|-------|-------------|------------------|----------------|
| **A comprehensive review of deepfake generation methods, detection strategies and open challenges** | [Springer Open Access](https://link.springer.com/article/10.1007/s44163-026-01842-8) | Comprehensive taxonomy of detection methods; covers IoT/resource-constrained scenarios | Establishes your taxonomy; directly relevant to "resource-constrained" theme |
| **Visual Deepfake Detection: Review of Techniques, Tools, Limitations, and Future Prospects** | [IEEE Access Open Access](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10816641) | Systematic overview of detection techniques, datasets, and evaluation metrics | Foundational understanding; free IEEE Access paper |

**Team Deliverable (End of Day 2):** Shared annotated bibliography (8-10 papers) with 2-3 sentence summaries. Divide: Person A covers detection architectures, Person B covers compression/efficiency, Person C covers edge deployment.

---

### Day 3–4: Real-Time & Edge-Specific Literature

**Core Reading (Free Access):**

| Paper | Link/Access | Key Contribution | Why It Matters |
|-------|-------------|------------------|----------------|
| **Real-Time Deepfake Detection Using a Hybrid MobileNet-LSTM Model** | [Atlantis Press Open Access](https://www.atlantis-press.com/proceedings/icisd-25/126017010) | Hybrid CNN-LSTM optimized for edge devices; real-time performance | **Directly relevant**—edge-optimized video detection |
| **Single-layer KAN for deepfake classification: Balancing efficiency and performance in resource constrained environments** | [PLOS ONE Open Access](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0326565) | Ultra-lightweight model: 13.11M params, 26.21M FLOPs | **Core reference**—ideal for asymmetric allocation on constrained hardware |
| **A Spatial-Frequency Aware Multi-Scale Fusion Network for Real-Time Deepfake Detection** | [arXiv Preprint](https://arxiv.org/abs/2508.20449) | Lightweight architecture (SFMFNet) for real-time detection; multi-scale fusion | Real-time detection architecture with free access |

**Team Deliverable (End of Day 4):** Comparison matrix:
- Model architecture
- Accuracy vs. baseline
- Inference time
- Model size / FLOPs
- Deployment target (mobile/edge/cloud)

---

### Day 5: "Asymmetric Resource Allocation" & Advanced Methods

**Core Reading (Free Access):**

| Paper | Link/Access | Key Contribution | Why It Matters |
|-------|-------------|------------------|----------------|
| **Unleashing Vision-Language Semantics for Deepfake Video Detection** | [arXiv Preprint](https://arxiv.org/abs/2603.24454) | Vision-language approach for deepfake detection; superior generalization | Advanced detection; language-guided reasoning for asymmetric allocation |
| **AuthGuard: Generalizable Deepfake Detection via Language Guidance** | [arXiv Preprint](https://arxiv.org/pdf/2506.04501) | Language guidance for improved generalization; CVF Open Access | Valuable for asymmetric reasoning; shows how to detect where visual cues are weak |
| **DistilDIRE: A Small, Fast, Cheap and Lightweight Diffusion Synthesized Deepfake Detection** | [arXiv Preprint](https://arxiv.org/pdf/2406.00856) | 97% reduction in computational demand; lightweight distillation | **Critical reference**—shows ultra-lightweight detection is achievable |

**Team Deliverable (End of Day 5):** 3-5 page **problem statement draft** identifying:
- The specific "asymmetry" you're addressing (e.g., frame-level vs. batch-level, spatial vs. temporal, static vs. dynamic regions)
- Current gap in literature
- Proposed contribution positioning

---

## Phase 2: Methodology Design (Days 6–10)

### Day 6–7: Architecture Selection

**Key Decision Points:**

1. **Base Architecture**: Consider these free/available options:
   - **MobileNet-LSTM**: Proven for edge deployment; real-time performance
   - **KAN**: Ultra-lightweight (13.11M params, 26.21M FLOPs)—ideal for the "lightweight" side of asymmetry
   - **SFMFNet**: Real-time performance with multi-scale fusion

2. **Compression Strategy** (inspired by DistilDIRE):
   - Knowledge distillation: Transfer from larger teacher model to lightweight student
   - Quantization: Reduce precision while maintaining accuracy
   - Pruning: Remove redundant connections

3. **"Asymmetric" Element**: 
   - Could allocate more compute to:
     - Suspicious frames (based on confidence scores)
     - Spatial regions vs. background
     - Temporal windows with high motion
   - **Language guidance** (inspired by AuthGuard) could help decide where to allocate resources
   - This is your **novel contribution**—define this explicitly

**Team Deliverable (End of Day 7):** Architecture diagram with labeled components and resource allocation flow.

---

### Day 8–10: Technical Specification

**Dataset Selection (All Free):**
- **Celeb-DF(v2)**: [Free Download](https://www.kaggle.com/datasets/reubensuju/celeb-df-v2)
- **FaceForensics++**: [Free Download](https://github.com/ondyari/FaceForensics)
- **DFDC**: [Kaggle Free](https://www.kaggle.com/c/deepfake-detection-challenge)

**Evaluation Metrics:**
- Accuracy, AUC (primary)
- Inference time per frame/batch
- Model size (MB)
- FLOPs
- Memory usage
- Battery impact (if mobile)

**Technical Deliverable:** Detailed methodology section covering:
1. Data preprocessing (frame extraction, normalization)
2. Model architecture (layers, parameter counts)
3. Asymmetric resource allocation mechanism (algorithm description)
4. Training procedure (loss function, optimization)
5. Evaluation protocol (cross-validation, baselines)

---

## Phase 3: Draft Writing (Days 11–18)

### Day 11–12: Introduction & Related Work

**Structure:**

1. **Introduction** (2-3 pages):
   - Deepfake threat landscape (statistics if available)
   - Problem: accuracy vs. latency tradeoff
   - The "asymmetric resource allocation" concept
   - Thesis contributions (3-4 bullet points)
   - Paper outline

2. **Related Work** (4-5 pages):
   - Deepfake detection methods (cue-based, data-driven)
   - Real-time detection approaches
   - Model compression (quantization, pruning, distillation)
   - Edge deployment systems
   - **Your unique positioning**: clearly state what's missing

---

### Day 13–14: Methodology & Experiments

**Methodology** (4-5 pages):
- Detailed architecture description
- Asymmetric allocation algorithm (pseudocode)
- Training details
- Implementation specifics

**Experiments** (3-4 pages):
- Datasets
- Baselines (Xception, MobileNet-LSTM, KAN, etc.)
- Results tables
- Ablation studies (with/without your allocation mechanism)
- Discussion of tradeoffs

---

### Day 15–16: Results & Discussion

**Results Section:**
- Accuracy comparisons
- Latency benchmarks
- Resource usage (model size, memory, FLOPs)
- Visualization of resource allocation patterns

**Discussion:**
- What the results mean
- Limitations
- Generalization concerns
- Future work

---

### Day 17–18: Polish & Integration

- Introduction+Conclusion alignment
- Abstract writing
- Figure creation (architecture diagram, results visualizations, resource allocation heatmaps)
- Bibliography formatting (check DOI references)
- Internal review (each team member reviews another's sections)

---

## Critical Success Factors

### 1. Define "Asymmetric" Specifically
Your key differentiator. Possible interpretations:
- **Temporal asymmetry**: More frames processed when motion detected
- **Spatial asymmetry**: Facial regions get high-res, background low-res
- **Model asymmetry**: Heavy model for challenging inputs, lightweight for easy ones
- **Layer asymmetry**: Earlier layers use low precision, later layers high precision
- **Language-guided asymmetry**: Use vision-language models to reason where resources should go

### 2. Leverage Free Pre-trained Models
All major deep learning frameworks offer free pre-trained models:
- **PyTorch Hub**: torchvision.models (ResNet, EfficientNet, MobileNet)
- **TensorFlow Hub**: Many lightweight models available
- **Hugging Face**: Vision-language models

### 3. Balance Novelty and Feasibility
With 18 days, you likely won't fully implement. Focus on:
- Strong literature review
- Well-defined methodology
- Preliminary results (if possible)
- Convincing argument for your approach's merit

### 4. Team Division Strategy

| Phase | Person A (Model/Architecture) | Person B (Systems/Edge) | Person C (Evaluation/Theory) |
|-------|------------------------------|------------------------|------------------------------|
| Days 1-5 | Detection models | Edge platforms | Survey synthesis |
| Days 6-10 | Architecture design | Allocation mechanism | Metric definition |
| Days 11-14 | Methodology draft | Implementation details | Experiments draft |
| Days 15-18 | Results/Models | Results/Systems | Discussion/Conclusion |

---

## 📚 Complete Free Paper Reference List

| # | Paper | Year | Link | Key Insight |
|---|-------|------|------|-------------|
| 1 | Review: Deepfake generation, detection strategies and open challenges | 2026 | [Springer OA](https://link.springer.com/article/10.1007/s44163-026-01842-8) | Comprehensive taxonomy; resource-constrained focus |
| 2 | Review: Visual Deepfake Detection (IEEE Access) | 2025 | [IEEE OA](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10816641) | Systematic overview of detection techniques |
| 3 | Real-Time Hybrid MobileNet-LSTM | 2025 | [Atlantis Press](https://www.atlantis-press.com/proceedings/icisd-25/126017010) | Edge-optimized real-time detection |
| 4 | Single-layer KAN for Deepfake Classification | 2025 | [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0326565) | Ultra-lightweight: 13.11M params, 26.21M FLOPs |
| 5 | Spatial-Frequency Aware Multi-Scale Fusion (SFMFNet) | 2025 | [arXiv](https://arxiv.org/abs/2508.20449) | Lightweight real-time architecture |
| 6 | Unleashing Vision-Language Semantics | 2025 | [arXiv Preprint](https://arxiv.org/abs/2603.24454)  | Language-guided detection |
| 7 | AuthGuard: Language Guidance for Deepfake Detection | 2026 | [arXiv Preprint](https://arxiv.org/pdf/2506.04501) | Language reasoning for detection |
| 8 | DistilDIRE: Ultra-lightweight Diffusion Detection | 2024 | [arXiv Preprint](https://arxiv.org/pdf/2406.00856) | 97% compute reduction via distillation |

---

## Deliverables Checklist

- [ ] Annotated bibliography (8-10 papers)
- [ ] Literature review draft (5-6 pages)
- [ ] Problem statement (2 pages)
- [ ] Methodology with architecture diagram
- [ ] Experiments plan with dataset selection
- [ ] Full draft: Introduction through Conclusion
- [ ] Figures and tables
- [ ] Abstract
- [ ] Bibliography (consistent formatting)

---

## Final Note

The "asymmetric resource allocation" framing is your competitive edge. The literature shows lightweight models exist (KAN, DistilDIRE), but none explicitly address dynamic, context-aware resource distribution. If you can articulate this gap and propose a concrete mechanism, your thesis has strong potential.

**All resources listed above are 100% free and accessible without university subscriptions.**

**Good luck with your thesis!**