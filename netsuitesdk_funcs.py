"""مولّد تلقائياً — مكتبة netsuitesdk لـ APL.

مكتبة netsuitesdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية netsuitesdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NETSUITESDK_FUNCS = {
    "نيتسويتيسدك_ابي_أساس_ابي_أساس": "netsuitesdk.api.base.ApiBase",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_إنشاء_باجيناتيد_سيرتش": "netsuitesdk.api.base.ApiBase.create_paginated_search",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_احذف": "netsuitesdk.api.base.ApiBase.delete",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_بوست": "netsuitesdk.api.base.ApiBase.post",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_بويلد_ريكورد_ريف_فيلدس": "netsuitesdk.api.base.ApiBase.build_record_ref_fields",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_بويلد_سيمبل_فيلدس": "netsuitesdk.api.base.ApiBase.build_simple_fields",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_جلب": "netsuitesdk.api.base.ApiBase.get",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_جلب_ريف": "netsuitesdk.api.base.ApiBase.get_ref",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_جلب_كل": "netsuitesdk.api.base.ApiBase.get_all",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_جلب_كل_جينيراتور": "netsuitesdk.api.base.ApiBase.get_all_generator",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_سيرتش": "netsuitesdk.api.base.ApiBase.search",
    "نيتسويتيسدك_ابي_أساس_ابي_أساس_عدد": "netsuitesdk.api.base.ApiBase.count",
    "نيتسويتيسدك_ابي_ادف_ينتير_كومباني_جاورنال_ينتريس_ادف_ينتير_كومباني_جاورنال_ينتريس": "netsuitesdk.api.adv_inter_company_journal_entries.AdvInterCompanyJournalEntries",
    "نيتسويتيسدك_ابي_اكاونتس_اكاونتس": "netsuitesdk.api.accounts.Accounts",
    "نيتسويتيسدك_ابي_بروجيكتس_بروجيكتس": "netsuitesdk.api.projects.Projects",
    "نيتسويتيسدك_ابي_بروجيكتس_بروجيكتس_جلب_ريكوردس_جينيراتور": "netsuitesdk.api.projects.Projects.get_records_generator",
    "نيتسويتيسدك_ابي_بريك_ليفيل_بريك_ليفيل": "netsuitesdk.api.price_level.PriceLevel",
    "نيتسويتيسدك_ابي_بيلينج_اكاونت_بيلينج_اكاونت": "netsuitesdk.api.billing_account.BillingAccount",
    "نيتسويتيسدك_ابي_بيلينج_اكاونت_بيلينج_اكاونت_بوست": "netsuitesdk.api.billing_account.BillingAccount.post",
    "نيتسويتيسدك_ابي_تاكس_جراوبس_تاكس_جراوبس": "netsuitesdk.api.tax_groups.TaxGroups",
    "نيتسويتيسدك_ابي_تاكس_عناصر_تاكس_عناصر": "netsuitesdk.api.tax_items.TaxItems",
    "نيتسويتيسدك_ابي_تيرمس_تيرمس": "netsuitesdk.api.terms.Terms",
    "نيتسويتيسدك_ابي_تيرمس_تيرمس_بوست": "netsuitesdk.api.terms.Terms.post",
    "نيتسويتيسدك_ابي_جاورنال_ينتريس_جاورنال_ينتريس": "netsuitesdk.api.journal_entries.JournalEntries",
    "نيتسويتيسدك_ابي_جاورنال_ينتريس_جاورنال_ينتريس_بوست": "netsuitesdk.api.journal_entries.JournalEntries.post",
    "نيتسويتيسدك_ابي_جاورنال_ينتريس_جاورنال_ينتريس_جلب_كل_جينيراتور": "netsuitesdk.api.journal_entries.JournalEntries.get_all_generator",
    "نيتسويتيسدك_ابي_ديبارتمينتس_ديبارتمينتس": "netsuitesdk.api.departments.Departments",
    "نيتسويتيسدك_ابي_سوبسيدياريس_سوبسيدياريس": "netsuitesdk.api.subsidiaries.Subsidiaries",
    "نيتسويتيسدك_ابي_عناصر_عناصر": "netsuitesdk.api.items.Items",
    "نيتسويتيسدك_ابي_عناصر_عناصر_جلب_ريكوردس_جينيراتور": "netsuitesdk.api.items.Items.get_records_generator",
    "نيتسويتيسدك_ابي_عناصر_عناصر_جلب_كل_جينيراتور": "netsuitesdk.api.items.Items.get_all_generator",
    "نيتسويتيسدك_ابي_فولديرس_فولديرس": "netsuitesdk.api.folders.Folders",
    "نيتسويتيسدك_ابي_فولديرس_فولديرس_بوست": "netsuitesdk.api.folders.Folders.post",
    "نيتسويتيسدك_ابي_فيليس_فيليس": "netsuitesdk.api.files.Files",
    "نيتسويتيسدك_ابي_فيليس_فيليس_بوست": "netsuitesdk.api.files.Files.post",
    "نيتسويتيسدك_ابي_فيندور_بيلس_فيندور_بيلس": "netsuitesdk.api.vendor_bills.VendorBills",
    "نيتسويتيسدك_ابي_فيندور_بيلس_فيندور_بيلس_بوست": "netsuitesdk.api.vendor_bills.VendorBills.post",
    "نيتسويتيسدك_ابي_فيندور_بيلس_فيندور_بيلس_جلب_كل_جينيراتور": "netsuitesdk.api.vendor_bills.VendorBills.get_all_generator",
    "نيتسويتيسدك_ابي_فيندور_بيمينتس_فيندور_بيمينتس": "netsuitesdk.api.vendor_payments.VendorPayments",
    "نيتسويتيسدك_ابي_فيندور_بيمينتس_فيندور_بيمينتس_بوست": "netsuitesdk.api.vendor_payments.VendorPayments.post",
    "نيتسويتيسدك_ابي_فيندور_بيمينتس_فيندور_بيمينتس_جلب_كل_جينيراتور": "netsuitesdk.api.vendor_payments.VendorPayments.get_all_generator",
    "نيتسويتيسدك_ابي_فيندور_كريديتس_فيندور_كريديتس": "netsuitesdk.api.vendor_credits.VendorCredits",
    "نيتسويتيسدك_ابي_فيندور_كريديتس_فيندور_كريديتس_بوست": "netsuitesdk.api.vendor_credits.VendorCredits.post",
    "نيتسويتيسدك_ابي_فيندورس_فيندورس": "netsuitesdk.api.vendors.Vendors",
    "نيتسويتيسدك_ابي_فيندورس_فيندورس_بوست": "netsuitesdk.api.vendors.Vendors.post",
    "نيتسويتيسدك_ابي_فيندورس_فيندورس_جلب_ريكوردس_جينيراتور": "netsuitesdk.api.vendors.Vendors.get_records_generator",
    "نيتسويتيسدك_ابي_كريديت_ميموس_كريديت_ميموس": "netsuitesdk.api.credit_memos.CreditMemos",
    "نيتسويتيسدك_ابي_كريديت_ميموس_كريديت_ميموس_بوست": "netsuitesdk.api.credit_memos.CreditMemos.post",
    "نيتسويتيسدك_ابي_كلاسيفيكاتيونس_كلاسيفيكاتيونس": "netsuitesdk.api.classifications.Classifications",
    "نيتسويتيسدك_ابي_كورينسيس_كورينسيس": "netsuitesdk.api.currencies.Currencies",
    "نيتسويتيسدك_ابي_كورينسيس_كورينسيس_جلب_كل": "netsuitesdk.api.currencies.Currencies.get_all",
    "نيتسويتيسدك_ابي_كورينسيس_كورينسيس_جلب_كل_جينيراتور": "netsuitesdk.api.currencies.Currencies.get_all_generator",
    "نيتسويتيسدك_ابي_كوستوم_ريكورد_أنواع_كوستوم_ريكورد_أنواع": "netsuitesdk.api.custom_record_types.CustomRecordTypes",
    "نيتسويتيسدك_ابي_كوستوم_ريكورد_أنواع_كوستوم_ريكورد_أنواع_جلب_كل_حسب_يد": "netsuitesdk.api.custom_record_types.CustomRecordTypes.get_all_by_id",
    "نيتسويتيسدك_ابي_كوستوم_ريكورد_أنواع_كوستوم_ريكورد_أنواع_عدد": "netsuitesdk.api.custom_record_types.CustomRecordTypes.count",
    "نيتسويتيسدك_ابي_كوستوم_ريكوردس_كوستوم_ريكوردس": "netsuitesdk.api.custom_records.CustomRecords",
    "نيتسويتيسدك_ابي_كوستوم_ريكوردس_كوستوم_ريكوردس_بوست": "netsuitesdk.api.custom_records.CustomRecords.post",
    "نيتسويتيسدك_ابي_كوستوم_سيجمينتس_كوستوم_سيجمينتس": "netsuitesdk.api.custom_segments.CustomSegments",
    "نيتسويتيسدك_ابي_كوستوم_سيجمينتس_كوستوم_سيجمينتس_جلب_كل": "netsuitesdk.api.custom_segments.CustomSegments.get_all",
    "نيتسويتيسدك_ابي_كوستوم_سيجمينتس_كوستوم_سيجمينتس_جلب_كل_جينيراتور": "netsuitesdk.api.custom_segments.CustomSegments.get_all_generator",
    "نيتسويتيسدك_ابي_كوستوم_ليستس_كوستوم_ليستس": "netsuitesdk.api.custom_lists.CustomLists",
    "نيتسويتيسدك_ابي_كوستوم_ليستس_كوستوم_ليستس_جلب_كل": "netsuitesdk.api.custom_lists.CustomLists.get_all",
    "نيتسويتيسدك_ابي_كوستوم_ليستس_كوستوم_ليستس_جلب_كل_جينيراتور": "netsuitesdk.api.custom_lists.CustomLists.get_all_generator",
    "نيتسويتيسدك_ابي_كوستوميرس_كوستوميرس": "netsuitesdk.api.customers.Customers",
    "نيتسويتيسدك_ابي_كوستوميرس_كوستوميرس_بوست": "netsuitesdk.api.customers.Customers.post",
    "نيتسويتيسدك_ابي_كوستوميرس_كوستوميرس_جلب_ريكوردس_جينيراتور": "netsuitesdk.api.customers.Customers.get_records_generator",
    "نيتسويتيسدك_ابي_لوكاتيونس_لوكاتيونس": "netsuitesdk.api.locations.Locations",
    "نيتسويتيسدك_ابي_وساج_وساج": "netsuitesdk.api.usage.Usage",
    "نيتسويتيسدك_ابي_وساج_وساج_بوست": "netsuitesdk.api.usage.Usage.post",
    "نيتسويتيسدك_ابي_يكسبينس_ريبورتس_يكسبينس_ريبورتس": "netsuitesdk.api.expense_reports.ExpenseReports",
    "نيتسويتيسدك_ابي_يكسبينس_ريبورتس_يكسبينس_ريبورتس_بوست": "netsuitesdk.api.expense_reports.ExpenseReports.post",
    "نيتسويتيسدك_ابي_يكسبينس_ريبورتس_يكسبينس_ريبورتس_جلب_كل_جينيراتور": "netsuitesdk.api.expense_reports.ExpenseReports.get_all_generator",
    "نيتسويتيسدك_ابي_يكسبينس_كاتيجوريس_يكسبينس_كاتيجوري": "netsuitesdk.api.expense_categories.ExpenseCategory",
    "نيتسويتيسدك_ابي_يمبلويس_يمبلويس": "netsuitesdk.api.employees.Employees",
    "نيتسويتيسدك_ابي_يمبلويس_يمبلويس_بوست": "netsuitesdk.api.employees.Employees.post",
    "نيتسويتيسدك_ابي_يمبلويس_يمبلويس_جلب_ريكوردس_جينيراتور": "netsuitesdk.api.employees.Employees.get_records_generator",
    "نيتسويتيسدك_ابي_يمبلويس_يمبلويس_جلب_كل_جينيراتور": "netsuitesdk.api.employees.Employees.get_all_generator",
    "نيتسويتيسدك_ابي_ينفويسيس_ينفويسيس": "netsuitesdk.api.invoices.Invoices",
    "نيتسويتيسدك_ابي_ينفويسيس_ينفويسيس_بوست": "netsuitesdk.api.invoices.Invoices.post",
    "نيتسويتيسدك_كونيكتيون_نيت_سويت_كونيكتيون": "netsuitesdk.connection.NetSuiteConnection",
    "نيتسويتيسدك_يرورس_بارسير_خطأ_بارسير": "netsuitesdk.errors.parser.ErrorParser",
    "نيتسويتيسدك_يرورس_بارسير_خطأ_بارسير_جلب_ينتيتي_قيم": "netsuitesdk.errors.parser.ErrorParser.get_entity_values",
    "نيتسويتيسدك_يرورس_بارسير_خطأ_بارسير_يكسبورت_خطأ_بارسير": "netsuitesdk.errors.parser.ErrorParser.export_error_parser",
    "نيتسويتيسدك_يرورس_هيلبيرس_ريبلاك_أرقام": "netsuitesdk.errors.helpers.replace_numbers",
    "نيتسويتيسدك_يرورس_هيلبيرس_كونفيرت_إلى_كاميلكاس": "netsuitesdk.errors.helpers.convert_to_camelcase",
    "نيتسويتيسدك_يرورس_هيلبيرس_يكسبورت_خطأ_ماتشير": "netsuitesdk.errors.helpers.export_error_matcher",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت": "netsuitesdk.internal.client.NetSuiteClient",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_احذف": "netsuitesdk.internal.client.NetSuiteClient.delete",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_باسيك_سترينجفيلد_سيرتش": "netsuitesdk.internal.client.NetSuiteClient.basic_stringfield_search",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_باسيك_سيرتش_فاكتوري": "netsuitesdk.internal.client.NetSuiteClient.basic_search_factory",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب": "netsuitesdk.internal.client.NetSuiteClient.get",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب_سيمبل_نوع": "netsuitesdk.internal.client.NetSuiteClient.get_simple_type",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب_كل": "netsuitesdk.internal.client.NetSuiteClient.getAll",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب_كومبليكس_نوع": "netsuitesdk.internal.client.NetSuiteClient.get_complex_type",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب_كومبليكس_نوع_اتريبوتيس": "netsuitesdk.internal.client.NetSuiteClient.get_complex_type_attributes",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب_كومبليكس_نوع_معلومات": "netsuitesdk.internal.client.NetSuiteClient.get_complex_type_info",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_جلب_كومبليكس_نوع_يليمينتس": "netsuitesdk.internal.client.NetSuiteClient.get_complex_type_elements",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_ريكويست": "netsuitesdk.internal.client.NetSuiteClient.request",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_سيرتش": "netsuitesdk.internal.client.NetSuiteClient.search",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_سيرتش_فاكتوري": "netsuitesdk.internal.client.NetSuiteClient.search_factory",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_سيرتش_مور_ويث_يد": "netsuitesdk.internal.client.NetSuiteClient.searchMoreWithId",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_ضبط_سيرتش_بريفيرينسيس": "netsuitesdk.internal.client.NetSuiteClient.set_search_preferences",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_كونيكت_تبا": "netsuitesdk.internal.client.NetSuiteClient.connect_tba",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_لوجاوت": "netsuitesdk.internal.client.NetSuiteClient.logout",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_لوجين": "netsuitesdk.internal.client.NetSuiteClient.login",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_وبسيرت": "netsuitesdk.internal.client.NetSuiteClient.upsert",
    "نيتسويتيسدك_ينتيرنال_وتيلس_باجيناتيد_سيرتش": "netsuitesdk.internal.utils.PaginatedSearch",
    "نيتسويتيسدك_ينتيرنال_وتيلس_باجيناتيد_سيرتش_جوتو_باج": "netsuitesdk.internal.utils.PaginatedSearch.goto_page",
    "نيتسويتيسدك_ينتيرنال_وتيلس_باجيناتيد_سيرتش_سيرتش": "netsuitesdk.internal.utils.PaginatedSearch.search",
    "نيتسويتيسدك_ينتيرنال_يكسيبتيونس_نيت_سويت_خطأ": "netsuitesdk.internal.exceptions.NetSuiteError",
    "نيتسويتيسدك_ينتيرنال_يكسيبتيونس_نيت_سويت_ريكويست_خطأ": "netsuitesdk.internal.exceptions.NetSuiteRequestError",
    "نيتسويتيسدك_ينتيرنال_يكسيبتيونس_نيت_سويت_لوجين_خطأ": "netsuitesdk.internal.exceptions.NetSuiteLoginError",
    "نيتسويتيسدك_ينتيرنال_يكسيبتيونس_نيت_سويت_معدل_حد_خطأ": "netsuitesdk.internal.exceptions.NetSuiteRateLimitError",
    "نيتسويتيسدك_ينتيرنال_يكسيبتيونس_نيت_سويت_نوع_خطأ": "netsuitesdk.internal.exceptions.NetSuiteTypeError",
}

NETSUITESDK_CONSTS = {
    "نيتسويتيسدك_ابي_ادف_ينتير_كومباني_جاورنال_ينتريس_ادف_ينتير_كومباني_جاورنال_ينتريس_TYPE_NAME": "netsuitesdk.api.adv_inter_company_journal_entries.AdvInterCompanyJournalEntries.TYPE_NAME",
    "نيتسويتيسدك_ابي_جاورنال_ينتريس_جاورنال_ينتريس_TYPE_NAME": "netsuitesdk.api.journal_entries.JournalEntries.TYPE_NAME",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_WSDL_URL_تيمبلات": "netsuitesdk.internal.client.NetSuiteClient.WSDL_URL_TEMPLATE",
    "نيتسويتيسدك_ينتيرنال_كلينت_نيت_سويت_كلينت_داتاسينتير_URL_تيمبلات": "netsuitesdk.internal.client.NetSuiteClient.DATACENTER_URL_TEMPLATE",
}

IMPORT_MODULES = ['netsuitesdk', 'netsuitesdk.api.accounts', 'netsuitesdk.api.adv_inter_company_journal_entries', 'netsuitesdk.api.base', 'netsuitesdk.api.billing_account', 'netsuitesdk.api.classifications', 'netsuitesdk.api.credit_memos', 'netsuitesdk.api.currencies', 'netsuitesdk.api.custom_lists', 'netsuitesdk.api.custom_record_types', 'netsuitesdk.api.custom_records', 'netsuitesdk.api.custom_segments', 'netsuitesdk.api.customers', 'netsuitesdk.api.departments', 'netsuitesdk.api.employees', 'netsuitesdk.api.expense_categories', 'netsuitesdk.api.expense_reports', 'netsuitesdk.api.files', 'netsuitesdk.api.folders', 'netsuitesdk.api.invoices', 'netsuitesdk.api.items', 'netsuitesdk.api.journal_entries', 'netsuitesdk.api.locations', 'netsuitesdk.api.price_level', 'netsuitesdk.api.projects', 'netsuitesdk.api.subsidiaries', 'netsuitesdk.api.tax_groups', 'netsuitesdk.api.tax_items', 'netsuitesdk.api.terms', 'netsuitesdk.api.usage', 'netsuitesdk.api.vendor_bills', 'netsuitesdk.api.vendor_credits', 'netsuitesdk.api.vendor_payments', 'netsuitesdk.api.vendors', 'netsuitesdk.connection', 'netsuitesdk.errors.helpers', 'netsuitesdk.errors.parser', 'netsuitesdk.internal.client', 'netsuitesdk.internal.exceptions', 'netsuitesdk.internal.utils']
IMPORT_CHECK = r"(?<![\w.])(?:netsuitesdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NETSUITESDK_HELP = [
    "# netsuitesdk - مكتبة netsuitesdk للغة APL",
]

_NETSUITESDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _netsuitesdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NETSUITESDK_CONSTS:
        return NETSUITESDK_CONSTS[word]
    if word in NETSUITESDK_FUNCS:
        return NETSUITESDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NETSUITESDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NETSUITESDK_TOKEN.sub(_netsuitesdk_replace, text)
