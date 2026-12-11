# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)

guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}

# TODO 1: cargar datos
ventas <- read.csv("data/ventas_diarias.csv")

# TODO 2: tablas de frecuencia (absoluta y relativa)
dias_region <- ventas |>
  count(region) |>
  mutate(prop = round(n / sum(n), 3))

dias_suc <- ventas |>
  count(sucursal) |>
  mutate(prop = round(n / sum(n), 3))

cat("Suma de días (región):", sum(dias_region$n),
    "| Suma de proporciones:", sum(dias_region$prop), "\n")
print(dias_region)
print(dias_suc)

# TODO 3: barras de días por región
p <- ggplot(dias_region, aes(x = reorder(region, -n), y = n)) +
  geom_col(fill = AZUL, color = "green") +
  labs(title = "Días de venta por región",
       x = "Región", y = "Días registrados") +
  scale_y_continuous(limits = c(0, 200)) +
  theme_minimal()
guardar(p, "barras_dias_region", width = 6, height = 3.8)

# TODO 4: barras de días por sucursal (horizontales)
p <- ggplot(dias_suc, aes(x = n, y = reorder(sucursal, n))) +
  geom_col(fill = AZUL, color = "white") +
  labs(title = "Días de venta por sucursal",
       x = "Días registrados", y = NULL) +
  scale_x_continuous(limits = c(0, 60)) +
  theme_minimal()
guardar(p, "barras_dias_sucursal", width = 6, height = 3.8)

# TODO 5: volumen por región y por sucursal, con venta media por día
vol_region <- ventas |>
  group_by(region) |>
  summarise(ventas = sum(ventas)) |>
  left_join(select(dias_region, region, dias = n), by = "region") |>
  mutate(media_dia = round(ventas / dias, 2))

vol_suc <- ventas |>
  group_by(sucursal) |>
  summarise(ventas = sum(ventas)) |>
  left_join(select(dias_suc, sucursal, dias = n), by = "sucursal") |>
  mutate(media_dia = round(ventas / dias, 2),
         prop = ventas / sum(ventas))

# TODO 6: barras de volumen
# Por región (verticales)
p <- ggplot(vol_region, aes(x = reorder(region, -ventas), y = ventas)) +
  geom_col(fill = AZUL, color = "white") +
  labs(title = "Volumen de ventas por región",
       x = "Región", y = "Ventas (USD)") +
  scale_y_continuous(limits = c(0, NA), labels = label_comma(),
                     expand = expansion(mult = c(0, 0.1))) +
  theme_minimal()
guardar(p, "barras_volumen_region", width = 6, height = 3.8)

# Por sucursal (horizontales, ordenadas por magnitud)
p <- ggplot(vol_suc, aes(x = ventas, y = reorder(sucursal, ventas))) +
  geom_col(fill = AZUL, color = "white") +
  labs(title = "Volumen de ventas por sucursal",
       x = "Ventas (USD)", y = NULL) +
  scale_x_continuous(limits = c(0, NA), labels = label_comma(),
                     expand = expansion(mult = c(0, 0.1))) +
  theme_minimal()
guardar(p, "barras_volumen_sucursal", width = 6, height = 3.8)

# TODO 7: pastel de región (2 categorías)
p <- ggplot(dias_region, aes(x = "", y = n, fill = region)) +
  geom_col(width = 1, color = "white") +
  coord_polar("y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5)) +
  scale_fill_manual(values = c("#0000FF", "#00FF00")) +
  labs(title = "Proporción de días por región", fill = "Región") +
  theme_void()
guardar(p, "pastel_dias_region", width = 5, height = 4)

# TODO 8: pastel de sucursal (5 categorías, por volumen)
p <- ggplot(vol_suc, aes(x = "", y = ventas, fill = reorder(sucursal, -ventas))) +
  geom_col(width = 1, color = "white") +
  coord_polar("y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white") +
  labs(title = "Participación de cada sucursal en el volumen de ventas",
       fill = "Sucursal") +
  theme_void()
guardar(p, "pastel_volumen_sucursal", width = 5.5, height = 4)

# TODO 9: tablas de referencia y confirmación
cat("\nPor región:\n");   print(vol_region)
cat("\nPor sucursal:\n"); print(select(vol_suc, -prop))
cat("\nGráficos generados: barras_dias_region, barras_dias_sucursal,",
    "barras_volumen_region, barras_volumen_sucursal,",
    "pastel_dias_region, pastel_volumen_sucursal\n")

cat("Listo: revisa los gráficos en figuras/\n")
