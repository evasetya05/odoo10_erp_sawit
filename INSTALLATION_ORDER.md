# Urutan Instalasi Module Odoo 10 - Tanpa Dependency Error

## PENTING: Module Odoo Standard HARUS Diinstall Terlebih Dahulu
Sebelum menginstall custom module, pastikan module Odoo bawaan sudah terinstall di database:

**Module Standar (install via Odoo UI):**
1. `base`
2. `stock`
3. `account`
4. `mail`
5. `hr_attendance`
6. `hr_contract`
7. `purchase_request`
8. `purchase_requisition`
9. `account_budget`
10. `hr_payroll`
11. `fleet`
12. `web_graph`
13. `telegram` (opsional, hanya jika gunakan telegram)
14. `asset` (opsional, hanya jika gunakan workshop)
15. `mro` (opsional, hanya jika gunakan maintenance)
16. `web` (biasanya sudah default)

---

## LEVEL 1: Module Base Custom (tidak bergantung module custom lain)
**Install setelah semua module standar terinstall**

1. `base_autoreset_sequence` - depends: base
2. `base_indonesia` - depends: base
3. `web_pg` - depends: base
4. `web_widget_color` - depends: base, web
5. `web_readonly_bypass` - depends: web
6. `hr_time_labour` - depends: hr_attendance
7. `estate_planting` - depends: base

---

## LEVEL 2: Module yang depend pada LEVEL 1
**Install setelah LEVEL 1 selesai**

1. `hr_indonesia` - depends: base, hr_attendance, hr_contract, base_indonesia
2. `estate` - depends: base, stock, hr_indonesia, account, mail, base_autoreset_sequence

---

## LEVEL 3: Module yang depend pada LEVEL 2
**Install setelah LEVEL 2 selesai (terutama `estate` dan `hr_indonesia`)**

1. `estate_nursery` - depends: estate, base
2. `estate_ffb` - depends: estate
3. `estate_stock` - depends: base, estate
4. `estate_payroll` - depends: base, estate, hr_payroll, hr_indonesia
5. `estate_dashboard` - depends: base, estate
6. `estate_gis` - depends: base, estate
7. `estate_planning` - depends: base, estate
8. `estate_rainfall` - depends: base, estate
9. `estate_hk_21` - depends: base, estate
10. `budget_indonesia` - depends: base, account_budget
11. `purchase_indonesia` - depends: base, base_indonesia, purchase_request, purchase_requisition, estate, account_budget

---

## LEVEL 4: Module yang depend pada LEVEL 3
**Install setelah LEVEL 3 selesai**

1. `estate_telegram` - depends: base, estate, telegram
2. `estate_account` - depends: base, estate_payroll, account
3. `estate_payrollffb` - depends: estate_payroll, estate_ffb
4. `estate_vehicle` - depends: base, fleet, estate_nursery

---

## LEVEL 5: Module Purchase Indonesia Extended
**Install setelah LEVEL 4 (terutama `purchase_indonesia`)**

1. `purchase_indonesia_account` - depends: base, purchase_indonesia
2. `purchase_indonesia_product_category` - depends: base, purchase_indonesia
3. `purchase_indonesia_product_stock` - depends: base, purchase_indonesia
4. `purchase_indonesia_recomendation_quotation` - depends: base, purchase_indonesia
5. `purchase_indonesia_service_receipt_note` - depends: base, purchase_indonesia
6. `purchase_indonesia_inventory_manage` - depends: base, purchase_indonesia
7. `purchase_indonesia_dashboard` - depends: base, purchase_indonesia, purchase_indonesia_account

---

## LEVEL 6: Module Advanced
**Install setelah LEVEL 5 selesai**

1. `estate_workshop` - depends: base, asset, mro, estate_vehicle
2. `purchase_indonesia_workshop` - depends: base, purchase_indonesia, estate_workshop
3. `fleet_payroll` - depends: base, estate_workshop, hr_payroll
4. `hr_fingerprint_ams` - depends: base, hr_attendance, hr_indonesia, estate_payroll, hr_time_labour

---

## LEVEL 7: Module Report & Extended
**Install setelah LEVEL 6 selesai**

1. `hr_fingerprint_report` - depends: base, hr_fingerprint_ams
2. `web_graph_extended` - depends: web_graph
3. `web_graph_improved` - depends: web_graph
4. `smile_audit` - depends: base

---

## CARA MENGINSTALL

### Via Odoo Web UI:
1. Buka Odoo dengan browser: `http://localhost:8069`
2. Ke menu: **Aplikasi** (atau **Apps**)
3. Filter: Cari module nama
4. Klik **Install** untuk setiap module (sesuai urutan di atas)

### Via Terminal (jika akses server direct):
```bash
# Install dengan command line
sudo -u odoo python odoo-bin -c /etc/odoo/odoo.conf -d database_name -i base_autoriteset_sequence,base_indonesia,hr_indonesia,estate --update=all
```

### Via Docker:
```bash
# masuk container
docker exec -it odoo10_odoo_1 bash

# atau jalankan langsung:
docker exec -it odoo10_odoo_1 python /odoo/openerp-server -c /etc/odoo/odoo.conf -d database_name -i level1_modules,level2_modules,etc --update=all
```

---

## TROUBLESHOOTING

### Jika masih ada error:
1. **Restart Odoo** setelah setiap beberapa module diinstall
2. **Jangan** skip module di tengah-tengah urutan
3. **Pastikan** semua module standard Odoo sudah installed terlebih dahulu
4. Jika module "Unmet dependencies", cek error message mana module yang belum terinstall

### Jika masih ada `AssertionError: Many2One relationships`:
- Pastikan **estate** diinstall sebelum **estate_nursery**
- Pastikan **estate_payroll** diinstall sebelum **hr_fingerprint_ams**
- Pastikan **purchase_indonesia** diinstall sebelum sub-module purchase_indonesia_*

---

## RINGKASAN QUICK REFERENCE

| Level | Module | Dependency |
|-------|--------|-----------|
| 1 | base_autoreset_sequence, base_indonesia, hr_time_labour, estate_planting | Standard Odoo only |
| 2 | hr_indonesia, estate | Level 1 + Standard |
| 3 | estate_nursery, estate_payroll, purchase_indonesia | Level 2 |
| 4 | estate_vehicle, estate_account, estate_payrollffb | Level 3 |
| 5 | purchase_indonesia_* (semua) | Level 4 |
| 6 | estate_workshop, fleet_payroll, hr_fingerprint_ams | Level 5 |
| 7 | hr_fingerprint_report, web_graph_*, smile_audit | Level 6 |
