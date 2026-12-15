> **What this file is for:** Steven's full-text notes (task S1, 11 Dec 2026) on the three moving-computing papers cited in Related work (`sections/03-related.tex`, last paragraph). For each paper: where it was read, whether the full text was read, and whether the sentence citing it is accurate, with a proposed sentence. All three were read in full; all three citations can stay. Radovanović et al. is confirmed, with a more precise wording proposed. Checked against `03-related.tex` at commit `68e85e5`.

# Source notes: Zheng 2020, Radovanović 2023, Wiesner 2021 (Steven, S1)

**The sentence in `03-related.tex` (paragraph "Moving computing in time and space"):**

> A separate line of work shifts flexible computing to hours or places where the grid is cleaner: across datacenters to use power that would otherwise be curtailed~\cite{zheng2020joule}, within a company's datacenters by limiting capacity in carbon-intensive hours~\cite{radovanovic2023}, and by delaying delay-tolerant jobs~\cite{wiesner2021}.

## Summary

| Key | Read in full? | Verdict | Change |
| --- | --- | --- | --- |
| zheng2020joule | Yes: the author manuscript (main text, experimental procedures, limitations and figure legends). Supplementary tables and equations were skimmed only. | Accurate | None needed. An optional, more precise wording is below. |
| radovanovic2023 | Yes: the arXiv preprint (2106.11750), all sections I–V. The IEEE TPWRS published version was not opened. | Accurate. The from-memory description is **confirmed**. | Optional: more precise wording below. |
| wiesner2021 | Yes: the arXiv preprint (2110.13234), all sections 1–7. The ACM published version was not opened. | Accurate, slightly narrow | Optional wording below. |

Pages and section numbers below refer to the versions actually read. The arXiv preprints may differ in small ways from the journal and proceedings versions.

## 1. zheng2020joule

- **Read:** eScholarship author manuscript, https://escholarship.org/uc/item/0336w11m (PDF: https://escholarship.org/content/qt0336w11m/qt0336w11m.pdf). It is a scanned copy with no text layer, so it was read page by page from rendered images. The publisher page (https://doi.org/10.1016/j.joule.2020.08.001) was blocked by a bot check and was not read.
- **Full text read:** yes, for the main text (manuscript pp. 1–9), the figure legends (p. 12) and the reference list. The supplementary tables, equations and figures (PDF pp. 18–31) were skimmed, not read line by line.
- **What the paper does:**
  - It migrates data-centre workloads from fossil-heavy PJM to data centres served by renewable-heavy CAISO during CAISO's curtailment hours. It uses CAISO curtailment data (2015–2019) and hourly generation data for both grids (2016–2019). Summary, p. 1.
  - Introduction, p. 2: "we evaluate the potential of the existing and additional data center capacities to absorb excess VRE and reduce GHG emissions by migrating data center workloads from PJM region."
  - Result, Summary, p. 1: migration within existing CAISO capacity "has the potential to reduce 113-239 KtCO2e yr⁻¹ of GHG emissions and absorb up to 62% of the total curtailment with negative abatement cost in 2019."
  - Grid intensity is life-cycle, average and hourly. Results, p. 3: PJM's annual average fell from 499 to 452 kgCO₂e/MWh in 2016–2019.
  - Discussion, p. 6: interactive workloads such as web search "are assumed not to be migrated." The paper models only delay-tolerant workloads.
- **Verdict on "across datacenters to use power that would otherwise be curtailed":** accurate. The paper moves load between regions (PJM → CAISO) to use excess solar and wind that would otherwise be curtailed.
- **Optional, more precise wording:**
  > across regions, moving delay-tolerant datacenter work from PJM to California to use solar and wind power that would otherwise be curtailed~\cite{zheng2020joule}
- **BibTeX:**
  - Journal, volume, issue, pages and year (Joule 4(10), 2208–2222, 2020) match the eScholarship metadata and the reference to this paper in Radovanović et al. (ref. 40).
  - The title in the bib entry is the published title. The manuscript's own title is slightly different ("…through data center load migration"); the published title is the one to cite.

## 2. radovanovic2023

- **Read:** arXiv preprint 2106.11750, "Carbon-Aware Computing for Datacenters", read in full as HTML at https://ar5iv.labs.arxiv.org/html/2106.11750 (abs: https://arxiv.org/abs/2106.11750). The published IEEE Transactions on Power Systems version (doi 10.1109/TPWRS.2022.3173250) was not opened.
- **Full text read:** yes, Sections I–V. The equations in Section III were read for their meaning, not re-derived.
- **What the paper does:**
  - Abstract: Google's "Carbon-Intelligent Compute Management … minimizes electricity-based carbon footprint and power infrastructure costs by delaying temporally flexible workloads."
  - Day-ahead "Virtual Capacity Curves (VCCs) … impose hourly limits on resources available to temporally flexible workloads while preserving overall daily capacity." Abstract and §I.
  - §I and §II-C: flexible jobs must finish within 24 hours. User-facing services (Search, Maps, YouTube) and cloud customers' VMs "are not temporally flexible and therefore not affected."
  - The system shifts in time only. §V: it "shifts datacenter computing in time and will soon also shift computing in space"; spatial shifting is future work (§IV).
  - Measured effect, §IV and §V: "a power consumption drop of 1-2% at times with the highest carbon intensity." It uses average carbon intensity forecasts from Tomorrow/electricityMap (§III).
  - Relevant to our margin, §IV: in example clusters the VCC sits about 18% and 33% above average demand "due to the uncertainty in the load forecast". This is the same kind of forecast-driven headroom we price.
- **Verdict on "within a company's datacenters by limiting capacity in carbon-intensive hours":** accurate. The from-memory description is **confirmed**. VCCs lower the hourly capacity available to flexible jobs when forecast carbon intensity is high, within Google's own fleet.
- **Proposed, more precise wording:**
  > within Google's datacenters by capping, a day ahead, the hourly capacity available to delay-tolerant jobs in carbon-intensive hours~\cite{radovanovic2023}
- **BibTeX:**
  - The preprint lists 15 authors; the entry gives 12 and "others", which is fine.
  - Venue, volume, pages and year (TPWRS 38(2), 1270–1280, 2023) were **not** checked against the publisher page.

## 3. wiesner2021

- **Read:** arXiv preprint 2110.13234, "Let's Wait Awhile: How Temporal Workload Shifting Can Reduce Carbon Emissions in the Cloud", read in full as HTML at https://ar5iv.labs.arxiv.org/html/2110.13234 (abs: https://arxiv.org/abs/2110.13234). The ACM Middleware '21 version (doi 10.1145/3464298.3493399) was not opened.
- **Full text read:** yes, Sections 1–7.
- **What the paper does:**
  - It studies "shifting delay-tolerant data center workloads towards times where the grid is expected to provide clean energy" in Germany, Great Britain, France and California, using 2020 data. §1, §3.1.
  - It is explicitly time-only: "We do not consider any forms of load migration between geo-distributed data centers." §1.
  - **Delaying and moving earlier:** scheduled workloads (e.g. nightly jobs) "can potentially be shifted in both directions of time, while ad hoc workloads can only be deferred into the future." §2.2, Figure 2.
  - **Average, not marginal, intensity:** it uses average carbon intensity and considers marginal intensity "no practical signal for demand management at this point due to high uncertainties" (§3.4). This supports our own choice of average intensity.
  - **Results:** shifting jobs whose results are not needed until the next working day cuts emissions "by over 5 % across all regions" (§7). Wider windows and interruptible jobs save more (§5).
- **Verdict on "by delaying delay-tolerant jobs":** accurate but slightly narrow. The paper also moves scheduled jobs earlier, and its framing is "temporal workload shifting".
- **Optional wording:**
  > and by shifting delay-tolerant jobs, such as nightly builds and machine-learning training, to cleaner hours~\cite{wiesner2021}
- **BibTeX:**
  - The authors and title match the preprint.
  - The pages (260–272) were **not** checked against the ACM page.

## What I could not check

- The publisher versions of all three papers (blocked or not opened). Page numbers above are for the versions read.
- The BibTeX page ranges for radovanovic2023 and wiesner2021.
- Zheng et al.'s supplementary tables and equations, beyond a skim.
