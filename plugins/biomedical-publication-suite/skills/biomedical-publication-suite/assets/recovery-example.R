# Synthetic trial. Run Rscript recovery-example.R next to its CSV to export both formats.
# The CSV represents supplied estimates and pointwise 95% confidence intervals
# from a repeated-measures model. Counts are participants assessed at each visit.
# Use the supplied contrasts. The two intervals for the means do not give their difference.
# Requires ggplot2 >= 3.5, ragg, Cairo graphics and Arial or a similar installed font.
#
# Suggested legend
#   Walking recovery after knee replacement in a synthetic randomized trial.
#   At hospital discharge, 240 adults were assigned equally to supervised or home
#   rehabilitation for 12 weeks. A, Numbers assessed at each visit. B, Estimated
#   group means. Points are offset slightly for visibility. Lines connect visits.
#   C, Supervised minus home. The filled diamond marks the primary comparison.
#   The fictional model uses all available observations by assigned group, with
#   categorical visit, group and their interaction, assuming data missing at random.
#   Intervals are pointwise 95% CIs without multiplicity adjustment. Comparisons
#   outside week 12 are exploratory. No test of change in the contrast is supplied.
#
# For the compact version omit the panel descriptions, keep the model and interval
# definitions, and report assessment counts in the text or table. The filled
# diamond still identifies the primary visit. At week 18 the interval is 1 to 43 m.
library(ggplot2)
library(grid)

results <- read.csv("recovery-example.csv")
groups <- c("Supervised", "Home")
randomized <- 240  # Trial record, independent of attendance
primary_week <- 12
visits <- c(0, 2, 6, 12, 18, 24)
results <- results[order(results$week), ]
means <- subset(results, series %in% groups)
effects <- subset(results, series == "Supervised minus home")
primary <- subset(effects, week == primary_week)
stopifnot(!anyDuplicated(results[c("series", "week")]), nrow(primary) == 1,
          all(results$series %in% c(groups, "Supervised minus home")),
          all(table(means$series, means$week) == 1), all(means$assessed > 0),
          all(groups %in% means$series), setequal(means$week, visits),
          setequal(effects$week, visits[-1]),
          all(results$lower <= results$metres & results$metres <= results$upper))

# One time scale underlies the schedule, the group means and the contrasts.
width <- 7
height <- 5.45
left <- 1.2
right <- 6.76
week_x <- function(week) left + (right - left) * week / max(visits)
ink <- "#191B1D"
muted <- "#4D5155"
light <- "#DADDE0"
colours <- c(Supervised = "#1B4590", Home = "#B94C05")
symbols <- c(Supervised = 16, Home = 15)
line_types <- c(Supervised = "solid", Home = "42")
font <- "Arial"

# Grid positions the headings and count rows in inches from the top left.
label <- function(x, y, text, size = 7.6, bold = FALSE, align = "left", colour = ink) {
  grid.text(text, unit(x, "in"), unit(height - y, "in"), just = align,
            gp = gpar(fontfamily = font, fontsize = size, col = colour,
                      fontface = if (bold) "bold" else "plain"))
}
heading <- function(letter, title, y) {
  grid.rect(unit(.2, "in"), unit(height - y, "in"), unit(.16, "in"), unit(.16, "in"),
            gp = gpar(col = ink, lwd = .85, fill = NA))
  label(.2, y, letter, 8.4, TRUE, "centre")
  label(.35, y, title, 8.8, TRUE)
}

# Draw just the ggplot data region within the same physical bounds in each panel.
draw_plot <- function(plot, top, bottom, ticks, limits, title) {
  panel <- plot + coord_cartesian(xlim = range(visits), ylim = limits, expand = FALSE, clip = "off") +
    scale_y_continuous(breaks = ticks) + theme_void(base_family = font) +
    theme(panel.grid.major.y = element_line(colour = light, linewidth = .23))
  pushViewport(viewport(x = unit(left, "in"), y = unit(height - bottom, "in"),
                        width = unit(right - left, "in"), height = unit(bottom - top, "in"),
                        just = c("left", "bottom")))
  grobs <- ggplotGrob(panel)
  grid.draw(grobs$grobs[[which(grobs$layout$name == "panel")]])
  popViewport()
  tick_y <- bottom - (ticks - limits[1]) * (bottom - top) / diff(limits)
  label(left - .09, tick_y, sub("^-", "−", ticks), align = "right", colour = muted)
  grid.text(title, unit(.53, "in"), unit(height - mean(c(top, bottom)), "in"), rot = 90,
            gp = gpar(col = ink, fontfamily = font, fontsize = 8))
}

# Small offsets separate intervals for the same visit.
means$x <- means$week + ifelse(means$series == "Supervised", -.14, .14)
profiles <- ggplot(means, aes(x, metres, colour = series)) +
  geom_line(aes(linetype = series), linewidth = .5) +
  geom_linerange(aes(ymin = lower, ymax = upper), linewidth = .4) +
  geom_point(aes(shape = series), size = 1.75) +
  scale_shape_manual(values = symbols) + scale_colour_manual(values = colours) +
  scale_linetype_manual(values = line_types)

contrast_plot <- function(cap_width) {
  ggplot(effects, aes(week, metres)) +
    geom_hline(yintercept = 0, linewidth = .34, colour = muted) +
    geom_errorbar(aes(ymin = lower, ymax = upper), linewidth = .42, width = cap_width, colour = ink) +
    geom_point(data = subset(effects, week != primary_week), shape = 23, fill = "white", size = 2.6, stroke = .55) +
    geom_point(data = primary, shape = 18, size = 3.2)
}

contrasts <- contrast_plot(.27) +
  geom_text(data = primary, aes(label = sprintf("Week %d (primary)\n%d m (%d to %d)", week, metres, lower, upper)),
            nudge_x = .55, nudge_y = -4.5, lineheight = 1.15, hjust = 0,
            family = font, fontface = "bold", size = 7.6, size.unit = "pt") +
  geom_text(data = subset(effects, week == max(visits)),
            aes(label = sub("-", "−", sprintf("%d m (%d to %d)", metres, lower, upper))),
            nudge_x = -.48, hjust = 1, family = font, size = 7.6, size.unit = "pt")

draw_figure <- function() {
  grid.newpage()
  heading("A", "Rehabilitation schedule and participants assessed", .18)
  trial <- sprintf("Synthetic trial after knee replacement (N = %d)", randomized)
  label(6.9, .18, trial, 7.2, align = "right", colour = muted)
  mid <- week_x(12)  # End of the assigned program
  grid.segments(unit(c(left, mid), "in"), unit(height - .52, "in"),
                unit(c(mid, right), "in"), unit(height - .52, "in"),
                gp = gpar(col = c(ink, "#95999D"), lwd = 1.45, lineend = "butt"))
  label(week_x(c(6,18)), .395, c("Assigned rehabilitation", "Follow-up"), align = "centre")
  grid.segments(unit(week_x(visits), "in"), unit(height - .48, "in"),
                unit(week_x(visits), "in"), unit(height - .56, "in"), gp = gpar(col = muted))
  label(.12, .66, "Week", bold = TRUE)
  label(week_x(visits), .66, visits, align = "centre", bold = TRUE)
  for (i in seq_along(groups)) {
    group <- groups[i]
    rows <- subset(means, series == group)
    y <- .67 + .175 * i
    grid.segments(unit(.11, "in"), unit(height - y, "in"),
                  unit(.34, "in"), unit(height - y, "in"),
                  gp = gpar(col = colours[group], lty = line_types[group], lwd = 1.1))
    grid.points(unit(.225, "in"), unit(height - y, "in"), pch = symbols[group],
                size = unit(.09, "in"), gp = gpar(col = colours[group]))
    label(.39, y, group)
    label(week_x(rows$week), y, rows$assessed, align = "centre")
  }

  heading("B", "Estimated mean 6-minute walk distance by group (95% CI)", 1.33)
  label(6.9, 1.33, "Symbols offset within visits", 7.2, align = "right", colour = muted)
  draw_plot(profiles, 1.53, 2.93, seq(200, 450, 50), c(200, 450), "Distance, m")
  label(week_x(visits), 3.09, visits, align = "centre", colour = muted)

  heading("C", "Mean difference in distance, supervised minus home (95% CI)", 3.4)
  draw_plot(contrasts, 3.61, 4.94, seq(-20, 60, 20), c(-20, 62), "Difference, m")
  label(week_x(visits), 5.08, visits, align = "centre", colour = muted)
  label(mean(c(left, right)), 5.3, "Weeks since randomization", 8.1, align = "centre")
}

ragg::agg_png("recovery-example.png", width = width, height = height, units = "in", res = 300)
draw_figure()
invisible(dev.off())
cairo_pdf("recovery-example.pdf", width = width, height = height, family = font)
draw_figure()
invisible(dev.off())

# One-column alternative for a paper focused on the contrast alone. Put the
# schedule, actual assessment counts and model description in the accompanying text.
compact <- contrast_plot(.68) +
  geom_text(data = primary, aes(label = sprintf("Primary\n%d m (%d to %d)", metres, lower, upper)),
            nudge_y = -28.5, vjust = .5, lineheight = 1.06, family = font,
            fontface = "bold", size = 7.3, size.unit = "pt") +
  scale_x_continuous(breaks = effects$week) +
  scale_y_continuous(breaks = seq(-20, 60, 20), labels = function(x) sub("^-", "−", x)) +
  labs(title = "6-minute walk distance after knee replacement",
       subtitle = "Supervised minus home rehabilitation (95% CI)",
       x = "Weeks since randomization", y = "Mean difference, m", caption = "Synthetic trial") +
  theme_minimal(base_family = font, base_size = 8) +
  theme(plot.title.position = "plot", plot.title = element_text(face = "bold", size = 8.7),
        plot.subtitle = element_text(size = 7.7), plot.caption = element_text(size = 7, colour = muted),
        axis.text = element_text(size = 7.5), axis.title = element_text(size = 8),
        panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        panel.grid.major.y = element_line(colour = light, linewidth = .24),
        plot.margin = margin(5, 6, 4, 5))

ggsave("recovery-compact.pdf", compact, device = cairo_pdf, width = 3.5, height = 2.62, bg = "white")
ggsave("recovery-compact.png", compact, device = ragg::agg_png, dpi = 300,
       width = 3.5, height = 2.62, bg = "white")
