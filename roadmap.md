# Roadmap: Real-Time Deepfake Detection and Stream Interception via Asymmetric Resource Allocation on Resource-Constrained Hardware

**Team of 3 | 18 Days to Initial Draft**

---

## Executive Summary

Your thesis tackles a critical gap: deepfake detection systems are either accurate (cloud-based, high-latency) or fast (edge-based, lower accuracy). The "asymmetric resource allocation" angle suggests you're proposing intelligent distribution of computational resources—heavy models where needed, lightweight processing where possible. This is timely and publishable.

---

## Phase 1: Literature Survey (Days 1–5)

### Day 1–2: Foundational Deepfake Detection

**Core Reading:**

| Paper | Key Contribution | Why It Matters |
|-------|------------------|----------------|
| Xie et al., "DeepFake detection in the AIGC era: A survey" | Categorizes detection into cue-based vs. data-driven methods | Establishes your taxonomy; essential for literature review section |
| Tao et al., "Unlocking the Potential of Lightweight Quantized Models" (IJCAI 2025) | 10.8x compute reduction, 12.4x storage reduction; surpasses SOTA with <5% FLOPs | **Core reference** for model compression techniques |
| Gerstner & Farid, "Detecting Real-Time Deep-Fake Videos Using Active Illumination" (CVPR 2022) | Active probing via illumination analysis | Foundational real-time detection approach |

**Team Deliverable (End of Day 2):** Shared annotated bibliography (10-12 papers) with 2-3 sentence summaries. Divide: Person A covers detection architectures, Person B covers compression/quantization, Person C covers edge deployment.

---

### Day 3–4: Real-Time & Edge-Specific Literature

**Core Reading:**

| Paper | Key Contribution | Why It Matters |
|-------|------------------|----------------|
| TemporalFormer (IEEE 2025) | EfficientFormerV2-based; 20ms inference per batch; 93.2% accuracy on Celeb-DF(v2) | **Directly relevant**—edge-optimized video detection |
| Lightweight Vision Transformer for Edge (IEEE 2026) | Pruning + quantization + knowledge distillation for ViT | Transformer-based lightweight approach |
| UnMask Mobile App (IEEE 2025) | DenseNet121 + EfficientNet-B0 with BiLSTM; multi-modal (image/audio/video) | Shows real-world mobile deployment feasibility |
| CatchAI (2025) | VAD + moving average post-processing; mobile audio detection | Audio-specific lightweight approach |

**Team Deliverable (End of Day 4):** Comparison matrix:
- Model architecture
- Accuracy vs. baseline
- Inference time
- Model size / FLOPs
- Deployment target (mobile/edge/cloud)

---

### Day 5: "Asymmetric Resource Allocation" Deep Dive

**Core Reading:**

| Paper | Key Contribution | Why It Matters |
|-------|------------------|----------------|
| FedMaxAdapt (IEEE 2026) | Dynamic per-layer pruning via gradient-importance; 40-50% sparsity with 90%+ accuracy | Sparse, adaptive allocation—**closest to your thesis theme** |
| Sentin-Edgde (Devpost 2026) | 3-layer forensic firewall; staggered initialization; 8-bit quantization | Real-world system design with asymmetric resource use (NPU for vision, CPU for metadata) |
| Tao et al., quantized framework | Shifted Logarithmic Redistribution Quantizer | Mathematical foundation for low-bit inference |

**Team Deliverable (End of Day 5):** 3-5 page **problem statement draft** identifying:
- The specific "asymmetry" you're addressing (e.g., frame-level vs. batch-level, spatial vs. temporal, static vs. dynamic regions)
- Current gap in literature
- Proposed contribution positioning

---

## Phase 2: Methodology Design (Days 6–10)

### Day 6–7: Architecture Selection

**Key Decision Points:**

1. **Base Architecture**: TemporalFormer (20ms/batch) or Quantized Vision Transformer? Consider:
   - TemporalFormer: Proven on video; temporal modeling built-in
   - Lightweight ViT: More flexible; can incorporate attention-based "where to allocate resources"

2. **Compression Strategy**: 
   - Quantization (Tao et al.): 10.8x compute reduction
   - Pruning (FedMaxAdapt): 40% sparsity with minimal accuracy loss
   - Knowledge distillation: Transfer from large teacher to small student

3. **"Asymmetric" Element**: 
   - Could allocate more compute to:
     - Suspicious frames (based on confidence scores)
     - Facial regions vs. background
     - Temporal windows with high motion
   - This is your **novel contribution**—define this explicitly

**Team Deliverable (End of Day 7):** Architecture diagram with labeled components and resource allocation flow.

---

### Day 8–10: Technical Specification

**Dataset Selection:**
- Celeb-DF(v2) (primary)
- FaceForensics++ (cross-domain validation)
- DFDC (challenging, large-scale)
- AVLIP / FakeAVCeleb if doing audio-visual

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
   - Model compression (quantization, pruning)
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
- Baselines (Xception, EfficientNet-B0, TemporalFormer, etc.)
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

### 2. Use the Latest Citations
The search results contain multiple 2025-2026 papers—these establish timeliness:
- IJCAI 2025 quantized framework
- IEEE 2025 TemporalFormer
- IEEE 2026 lightweight ViT
- MDPI 2026 UAV sensor framework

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

## Deliverables Checklist

- [ ] Annotated bibliography (10-15 papers)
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

The "asymmetric resource allocation" framing is your competitive edge. The literature shows lightweight models exist, but none explicitly address dynamic, context-aware resource distribution. If you can articulate this gap and propose a concrete mechanism, your thesis has strong potential.

**Good luck with your thesis!**