# Run Rscript patient-example.R in this directory. Requires ragg, Cairo and Arial.
#
# Suggested manuscript legend
# Preoperative biomarker results and follow-up after tumor resection.
# Each row represents one of 14 fictional patients, ordered by observed follow-up.
# M1 through M4 denote fictional biomarkers. Follow-up ends at first documented
# recurrence or, for patients without documented recurrence, at the last
# disease-free visit. Censoring leaves subsequent recurrence status unknown.
library(grid)

patients <- read.csv("patient-example.csv")
markers <- c("M1", "M2", "M3", "M4")
results <- c("Positive", "Negative", "Unassayed")
endpoints <- c("Recurrence", "Censored")
stopifnot(!anyNA(patients$patient_id), all(nzchar(patients$patient_id)),
          !anyDuplicated(patients$patient_id), all(as.matrix(patients[markers]) %in% results),
          all(patients$endpoint %in% endpoints), all(patients$months >= 0))

# Sort whole records once. The same row centers locate IDs, assays and follow-up.
patients <- patients[order(patients$months, patients$patient_id), ]
row_y <- .98 + .222 * (seq_len(nrow(patients)) - 1)
width <- 7
height <- max(row_y) + .38
marker_x <- seq(.84, 2.12, length.out = length(markers))
ticks <- seq(0, 24, 3)
stopifnot(all(patients$months <= max(ticks)))
month_x <- function(months) 2.53 + (6.43 - 2.53) * months / max(ticks)

ink <- "#191B1D"
muted <- "#4D5155"
navy <- "#1B4590"
vermilion <- "#C44E06"
font <- "Arial"

# Use physical units from the top left so the matrix and timeline share one grid.
xpos <- function(x) unit(x, "in")
ypos <- function(y) unit(height - y, "in")
label <- function(x, y, text, size = 7.6, bold = FALSE, align = "left", colour = ink) {
  grid.text(text, xpos(x), ypos(y), just = align,
            gp = gpar(fontfamily = font, fontsize = size, col = colour,
                      fontface = if (bold) "bold" else "plain"))
}
heading <- function(x, letter, title) {
  grid.rect(xpos(x), ypos(.19), unit(.16, "in"), unit(.16, "in"),
            gp = gpar(col = ink, lwd = .85))
  label(x, .19, letter, 8.4, TRUE, "centre")
  label(x + .15, .19, title, 8.8, TRUE)
}

# Draw the keys with the same marks used in the data rows.
assay <- function(x, y, result) {
  fill <- c(Positive = navy, Negative = "white", Unassayed = "white")
  border <- c(Positive = navy, Negative = "#81888D", Unassayed = NA)
  grid.rect(xpos(x), ypos(y), unit(.139, "in"), unit(.139, "in"),
            gp = gpar(fill = fill[result], col = border[result], lwd = .8))
  label(x, y, c(Positive = "+", Negative = "−", Unassayed = "×")[result],
        size = ifelse(result == "Unassayed", 10, 8.4), bold = TRUE, align = "centre",
        colour = ifelse(result == "Positive", "white", muted))
}
endpoint <- function(x, y, status) {
  event <- status == "Recurrence"
  grid.points(xpos(x), ypos(y), pch = ifelse(event, 23, 21), size = unit(.114, "in"),
              gp = gpar(col = ifelse(event, vermilion, ink),
                        fill = ifelse(event, vermilion, "white"), lwd = 1.15))
}

draw_figure <- function() {
  grid.newpage()
  heading(.2, "A", "Preoperative biomarkers")
  heading(2.53, "B", "Follow-up after tumor resection")
  label(6.88, .19, sprintf("Synthetic cohort (n = %d)", nrow(patients)),
        7.3, align = "right", colour = muted)

  key_x <- c(.2, .91, 1.65)
  assay(key_x, .46, results)
  label(key_x + .12, .46, results)
  key_x <- c(2.53, 4.47)
  endpoint(key_x, rep(.46, 2), endpoints)
  label(key_x + .12, .46, c("First documented recurrence", "Last disease-free visit (censored)"))

  label(.12, .74, "Patient", bold = TRUE)
  label(marker_x, .74, markers, bold = TRUE, align = "centre")
  label(.30, row_y, patients$patient_id, align = "centre")
  for (i in seq_along(markers)) {
    assay(marker_x[i], row_y, patients[[markers[i]]])
  }

  label(mean(month_x(ticks)), .74, "Months since surgery", bold = TRUE, align = "centre")
  guide_colour <- ifelse(ticks == 0, "#84898E", "#DFE2E5")
  grid.segments(xpos(month_x(ticks)), ypos(.85), xpos(month_x(ticks)),
                ypos(max(row_y) + .11), gp = gpar(col = guide_colour, lwd = .75))
  grid.segments(xpos(month_x(0)), ypos(row_y), xpos(month_x(patients$months)), ypos(row_y),
                gp = gpar(col = "#777E84", lwd = 1.3, lineend = "butt"))
  endpoint(month_x(patients$months), row_y, patients$endpoint)
  label(month_x(ticks), max(row_y) + .22, ticks, align = "centre", colour = muted)
  # Give each endpoint label clear space where it crosses a reference line.
  value_x <- month_x(patients$months) + .17
  grid.rect(xpos(value_x), ypos(row_y), width = unit(.17, "in"), height = unit(.125, "in"),
            gp = gpar(fill = "white", col = NA))
  label(value_x, row_y, patients$months, 7.2, align = "centre", colour = muted)
}

ragg::agg_png("patient-example.png", width = width, height = height, units = "in", res = 300)
draw_figure()
invisible(dev.off())
cairo_pdf("patient-example.pdf", width = width, height = height, family = font)
draw_figure()
invisible(dev.off())
