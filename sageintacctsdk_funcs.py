"""مولّد تلقائياً — مكتبة sageintacctsdk لـ APL.

مكتبة sageintacctsdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sageintacctsdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAGEINTACCTSDK_FUNCS = {
    "ساجينتاكتسدك_ابيس_اب_بيمينتس_AP_بيمينتس": "sageintacctsdk.apis.ap_payments.APPayments",
    "ساجينتاكتسدك_ابيس_اب_بيمينتس_AP_بيمينتس_جلب_كل": "sageintacctsdk.apis.ap_payments.APPayments.get_all",
    "ساجينتاكتسدك_ابيس_اب_ديتيل_AP_ديتيل": "sageintacctsdk.apis.ap_detail.APDetail",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس": "sageintacctsdk.apis.api_base.ApiBase",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_احذف": "sageintacctsdk.apis.api_base.ApiBase.delete",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_اقرأ_حسب_كويري": "sageintacctsdk.apis.api_base.ApiBase.read_by_query",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_بوست": "sageintacctsdk.apis.api_base.ApiBase.post",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_جلب": "sageintacctsdk.apis.api_base.ApiBase.get",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_جلب_حسب_كويري": "sageintacctsdk.apis.api_base.ApiBase.get_by_query",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_جلب_سيسيون_يد": "sageintacctsdk.apis.api_base.ApiBase.get_session_id",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_جلب_كل": "sageintacctsdk.apis.api_base.ApiBase.get_all",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_جلب_كل_جينيراتور": "sageintacctsdk.apis.api_base.ApiBase.get_all_generator",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_جلب_لوكوب": "sageintacctsdk.apis.api_base.ApiBase.get_lookup",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_حدّث": "sageintacctsdk.apis.api_base.ApiBase.update",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_ضبط_سيسيون_يد": "sageintacctsdk.apis.api_base.ApiBase.set_session_id",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_ضبط_سيندير_باسورد": "sageintacctsdk.apis.api_base.ApiBase.set_sender_password",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_ضبط_سيندير_يد": "sageintacctsdk.apis.api_base.ApiBase.set_sender_id",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_ضبط_شو_بريفات": "sageintacctsdk.apis.api_base.ApiBase.set_show_private",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_عدد": "sageintacctsdk.apis.api_base.ApiBase.count",
    "ساجينتاكتسدك_ابيس_ابي_أساس_ابي_أساس_فورمات_اند_سيند_ريكويست": "sageintacctsdk.apis.api_base.ApiBase.format_and_send_request",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس": "sageintacctsdk.apis.attachments.Attachments",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_إنشاء_اتاتشمينتس_فولدير": "sageintacctsdk.apis.attachments.Attachments.create_attachments_folder",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_احذف": "sageintacctsdk.apis.attachments.Attachments.delete",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_بوست": "sageintacctsdk.apis.attachments.Attachments.post",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_جلب_اتاتشمينت": "sageintacctsdk.apis.attachments.Attachments.get_attachment",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_جلب_فولدير": "sageintacctsdk.apis.attachments.Attachments.get_folder",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_جلب_كل_اتاتشمينتس": "sageintacctsdk.apis.attachments.Attachments.get_all_attachments",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_جلب_كل_فولديرس": "sageintacctsdk.apis.attachments.Attachments.get_all_folders",
    "ساجينتاكتسدك_ابيس_اتاتشمينتس_اتاتشمينتس_حدّث": "sageintacctsdk.apis.attachments.Attachments.update",
    "ساجينتاكتسدك_ابيس_ار_اجينج_AR_اجينج": "sageintacctsdk.apis.ar_aging.ARAging",
    "ساجينتاكتسدك_ابيس_ار_اجينج_AR_اجينج_جلب_اراجينج": "sageintacctsdk.apis.ar_aging.ARAging.get_araging",
    "ساجينتاكتسدك_ابيس_ار_بيمينتس_AR_بيمينتس": "sageintacctsdk.apis.ar_payments.ARPayments",
    "ساجينتاكتسدك_ابيس_ار_ينفويسيس_AR_ينفويسيس": "sageintacctsdk.apis.ar_invoices.ARInvoices",
    "ساجينتاكتسدك_ابيس_ار_ينفويك_عناصر_AR_ينفويك_عناصر": "sageintacctsdk.apis.ar_invoice_items.ARInvoiceItems",
    "ساجينتاكتسدك_ابيس_اكاونتس_اكاونتس": "sageintacctsdk.apis.accounts.Accounts",
    "ساجينتاكتسدك_ابيس_الوكاتيون_ينتري_الوكاتيون_ينتري": "sageintacctsdk.apis.allocation_entry.AllocationEntry",
    "ساجينتاكتسدك_ابيس_الوكاتيون_ينتري_الوكاتيون_ينتري_جلب_كل_جينيراتور": "sageintacctsdk.apis.allocation_entry.AllocationEntry.get_all_generator",
    "ساجينتاكتسدك_ابيس_الوكاتيونس_الوكاتيونس": "sageintacctsdk.apis.allocations.Allocations",
    "ساجينتاكتسدك_ابيس_بروجيكتس_بروجيكتس": "sageintacctsdk.apis.projects.Projects",
    "ساجينتاكتسدك_ابيس_بيلس_بيلس": "sageintacctsdk.apis.bills.Bills",
    "ساجينتاكتسدك_ابيس_بيلس_بيلس_حدّث_اتاتشمينت": "sageintacctsdk.apis.bills.Bills.update_attachment",
    "ساجينتاكتسدك_ابيس_تاسكس_تاسكس": "sageintacctsdk.apis.tasks.Tasks",
    "ساجينتاكتسدك_ابيس_تاكس_ديتيلس_تاكس_ديتيلس": "sageintacctsdk.apis.tax_details.TaxDetails",
    "ساجينتاكتسدك_ابيس_تاكس_سولوتيونس_تاكس_سولوتيونس": "sageintacctsdk.apis.tax_solutions.TaxSolutions",
    "ساجينتاكتسدك_ابيس_تشارج_كارد_اكاونتس_تشارج_كارد_اكاونتس": "sageintacctsdk.apis.charge_card_accounts.ChargeCardAccounts",
    "ساجينتاكتسدك_ابيس_تشارج_كارد_ترانساكتيونس_تشارج_كارد_ترانساكتيونس": "sageintacctsdk.apis.charge_card_transactions.ChargeCardTransactions",
    "ساجينتاكتسدك_ابيس_تشارج_كارد_ترانساكتيونس_تشارج_كارد_ترانساكتيونس_حدّث_اتاتشمينت": "sageintacctsdk.apis.charge_card_transactions.ChargeCardTransactions.update_attachment",
    "ساجينتاكتسدك_ابيس_تشيكينج_اكاونتس_تشيكينج_اكاونتس": "sageintacctsdk.apis.checking_accounts.CheckingAccounts",
    "ساجينتاكتسدك_ابيس_جاورنال_ينتريس_جاورنال_ينتريس": "sageintacctsdk.apis.journal_entries.JournalEntries",
    "ساجينتاكتسدك_ابيس_جل_ديتيل_GL_ديتيل": "sageintacctsdk.apis.gl_detail.GLDetail",
    "ساجينتاكتسدك_ابيس_ديبارتمينتس_ديبارتمينتس": "sageintacctsdk.apis.departments.Departments",
    "ساجينتاكتسدك_ابيس_ديمينسيون_قيم_ديمينسيون_قيم": "sageintacctsdk.apis.dimension_values.DimensionValues",
    "ساجينتاكتسدك_ابيس_ديمينسيون_قيم_ديمينسيون_قيم_جلب_كل": "sageintacctsdk.apis.dimension_values.DimensionValues.get_all",
    "ساجينتاكتسدك_ابيس_ديمينسيون_قيم_ديمينسيون_قيم_عدد": "sageintacctsdk.apis.dimension_values.DimensionValues.count",
    "ساجينتاكتسدك_ابيس_ديمينسيونس_ديمينسيونس": "sageintacctsdk.apis.dimensions.Dimensions",
    "ساجينتاكتسدك_ابيس_ديمينسيونس_ديمينسيونس_جلب_كل": "sageintacctsdk.apis.dimensions.Dimensions.get_all",
    "ساجينتاكتسدك_ابيس_ديمينسيونس_ديمينسيونس_جلب_وبجيكتس": "sageintacctsdk.apis.dimensions.Dimensions.get_objects",
    "ساجينتاكتسدك_ابيس_ديمينسيونس_ديمينسيونس_ينسبيكت_وبجيكتس": "sageintacctsdk.apis.dimensions.Dimensions.inspect_objects",
    "ساجينتاكتسدك_ابيس_ريفينوي_ريكوجنيتيون_ستشيدول_ينتريس_ريف_ريك_ستشيدول_ينتريس": "sageintacctsdk.apis.revenue_recognition_schedule_entries.RevRecScheduleEntries",
    "ساجينتاكتسدك_ابيس_ريفينوي_ريكوجنيتيون_ستشيدول_ينتريس_ريف_ريك_ستشيدول_ينتريس_جلب_كل": "sageintacctsdk.apis.revenue_recognition_schedule_entries.RevRecScheduleEntries.get_all",
    "ساجينتاكتسدك_ابيس_ريفينوي_ريكوجنيتيون_ستشيدوليس_ريف_ريك_ستشيدوليس": "sageintacctsdk.apis.revenue_recognition_schedules.RevRecSchedules",
    "ساجينتاكتسدك_ابيس_ريفينوي_ريكوجنيتيون_ستشيدوليس_ريف_ريك_ستشيدوليس_جلب_كل": "sageintacctsdk.apis.revenue_recognition_schedules.RevRecSchedules.get_all",
    "ساجينتاكتسدك_ابيس_ريمبورسيمينتس_ريمبورسيمينتس": "sageintacctsdk.apis.reimbursements.Reimbursements",
    "ساجينتاكتسدك_ابيس_ريمبورسيمينتس_ريمبورسيمينتس_جلب_كل": "sageintacctsdk.apis.reimbursements.Reimbursements.get_all",
    "ساجينتاكتسدك_ابيس_سافينجس_اكاونتس_سافينجس_اكاونتس": "sageintacctsdk.apis.savings_accounts.SavingsAccounts",
    "ساجينتاكتسدك_ابيس_سافينجس_اكاونتس_سافينجس_اكاونتس_جلب_كل": "sageintacctsdk.apis.savings_accounts.SavingsAccounts.get_all",
    "ساجينتاكتسدك_ابيس_عناصر_عناصر": "sageintacctsdk.apis.items.Items",
    "ساجينتاكتسدك_ابيس_فيندورس_فيندورس": "sageintacctsdk.apis.vendors.Vendors",
    "ساجينتاكتسدك_ابيس_فيندورس_فيندورس_جلب": "sageintacctsdk.apis.vendors.Vendors.get",
    "ساجينتاكتسدك_ابيس_كلاسيس_كلاسيس": "sageintacctsdk.apis.classes.Classes",
    "ساجينتاكتسدك_ابيس_كوست_أنواع_كوست_أنواع": "sageintacctsdk.apis.cost_types.CostTypes",
    "ساجينتاكتسدك_ابيس_كوستوميرس_كوستوميرس": "sageintacctsdk.apis.customers.Customers",
    "ساجينتاكتسدك_ابيس_كونتاكتس_كونتاكتس": "sageintacctsdk.apis.contacts.Contacts",
    "ساجينتاكتسدك_ابيس_كونتراكت_أسطر_كونتراكت_أسطر": "sageintacctsdk.apis.contract_lines.ContractLines",
    "ساجينتاكتسدك_ابيس_كونتراكتس_كونتراكتس": "sageintacctsdk.apis.contracts.Contracts",
    "ساجينتاكتسدك_ابيس_لوكاتيون_ينتيتيس_لوكاتيون_ينتيتيس": "sageintacctsdk.apis.location_entities.LocationEntities",
    "ساجينتاكتسدك_ابيس_لوكاتيونس_لوكاتيونس": "sageintacctsdk.apis.locations.Locations",
    "ساجينتاكتسدك_ابيس_وردير_ينتري_ترانساكتيونس_وردير_ينتري_ترانساكتيونس": "sageintacctsdk.apis.order_entry_transactions.OrderEntryTransactions",
    "ساجينتاكتسدك_ابيس_يكسبينس_أنواع_يكسبينس_أنواع": "sageintacctsdk.apis.expense_types.ExpenseTypes",
    "ساجينتاكتسدك_ابيس_يكسبينس_بيمينت_أنواع_يكسبينس_بيمينت_أنواع": "sageintacctsdk.apis.expense_payment_types.ExpensePaymentTypes",
    "ساجينتاكتسدك_ابيس_يكسبينس_ريبورتس_يكسبينس_ريبورتس": "sageintacctsdk.apis.expense_reports.ExpenseReports",
    "ساجينتاكتسدك_ابيس_يكسبينس_ريبورتس_يكسبينس_ريبورتس_حدّث_اتاتشمينت": "sageintacctsdk.apis.expense_reports.ExpenseReports.update_attachment",
    "ساجينتاكتسدك_ابيس_يمبلويس_يمبلويس": "sageintacctsdk.apis.employees.Employees",
    "ساجينتاكتسدك_ابيس_ينفينتوري_كونترول_بريك_قائمة_ينتريس_ينفينتوري_كونترول_بريك_قائمة_ينتريس": "sageintacctsdk.apis.inventory_control_price_list_entries.InventoryControlPriceListEntries",
    "ساجينتاكتسدك_ساجينتاكتسدك_ساج_ينتاكت_SDK": "sageintacctsdk.sageintacctsdk.SageIntacctSDK",
    "ساجينتاكتسدك_ساجينتاكتسدك_ساج_ينتاكت_SDK_حدّث_سيسيون_يد": "sageintacctsdk.sageintacctsdk.SageIntacctSDK.update_session_id",
    "ساجينتاكتسدك_ساجينتاكتسدك_ساج_ينتاكت_SDK_حدّث_سيندير_باسورد": "sageintacctsdk.sageintacctsdk.SageIntacctSDK.update_sender_password",
    "ساجينتاكتسدك_ساجينتاكتسدك_ساج_ينتاكت_SDK_حدّث_سيندير_يد": "sageintacctsdk.sageintacctsdk.SageIntacctSDK.update_sender_id",
    "ساجينتاكتسدك_ساجينتاكتسدك_ساج_ينتاكت_SDK_حدّث_شو_بريفات": "sageintacctsdk.sageintacctsdk.SageIntacctSDK.update_show_private",
    "ساجينتاكتسدك_يكسيبتيونس_بيانات_ينتيجريتي_وارنينج": "sageintacctsdk.exceptions.DataIntegrityWarning",
    "ساجينتاكتسدك_يكسيبتيونس_ساج_ينتاكت_SDK_خطأ": "sageintacctsdk.exceptions.SageIntacctSDKError",
    "ساجينتاكتسدك_يكسيبتيونس_ساج_ينتاكت_SDK_وارنينج": "sageintacctsdk.exceptions.SageIntacctSDKWarning",
    "ساجينتاكتسدك_يكسيبتيونس_منتهي_توكين_خطأ": "sageintacctsdk.exceptions.ExpiredTokenError",
    "ساجينتاكتسدك_يكسيبتيونس_نو_بريفيليج_خطأ": "sageintacctsdk.exceptions.NoPrivilegeError",
    "ساجينتاكتسدك_يكسيبتيونس_نوت_فاوند_عنصر_خطأ": "sageintacctsdk.exceptions.NotFoundItemError",
    "ساجينتاكتسدك_يكسيبتيونس_ورونج_بارامس_خطأ": "sageintacctsdk.exceptions.WrongParamsError",
    "ساجينتاكتسدك_يكسيبتيونس_ينتيرنال_سيرفير_خطأ": "sageintacctsdk.exceptions.InternalServerError",
    "ساجينتاكتسدك_يكسيبتيونس_ينفاليد_توكين_خطأ": "sageintacctsdk.exceptions.InvalidTokenError",
}

SAGEINTACCTSDK_CONSTS = {
}

IMPORT_MODULES = ['sageintacctsdk', 'sageintacctsdk.apis.accounts', 'sageintacctsdk.apis.allocation_entry', 'sageintacctsdk.apis.allocations', 'sageintacctsdk.apis.ap_detail', 'sageintacctsdk.apis.ap_payments', 'sageintacctsdk.apis.api_base', 'sageintacctsdk.apis.ar_aging', 'sageintacctsdk.apis.ar_invoice_items', 'sageintacctsdk.apis.ar_invoices', 'sageintacctsdk.apis.ar_payments', 'sageintacctsdk.apis.attachments', 'sageintacctsdk.apis.bills', 'sageintacctsdk.apis.charge_card_accounts', 'sageintacctsdk.apis.charge_card_transactions', 'sageintacctsdk.apis.checking_accounts', 'sageintacctsdk.apis.classes', 'sageintacctsdk.apis.contacts', 'sageintacctsdk.apis.contract_lines', 'sageintacctsdk.apis.contracts', 'sageintacctsdk.apis.cost_types', 'sageintacctsdk.apis.customers', 'sageintacctsdk.apis.departments', 'sageintacctsdk.apis.dimension_values', 'sageintacctsdk.apis.dimensions', 'sageintacctsdk.apis.employees', 'sageintacctsdk.apis.expense_payment_types', 'sageintacctsdk.apis.expense_reports', 'sageintacctsdk.apis.expense_types', 'sageintacctsdk.apis.gl_detail', 'sageintacctsdk.apis.inventory_control_price_list_entries', 'sageintacctsdk.apis.items', 'sageintacctsdk.apis.journal_entries', 'sageintacctsdk.apis.location_entities', 'sageintacctsdk.apis.locations', 'sageintacctsdk.apis.order_entry_transactions', 'sageintacctsdk.apis.projects', 'sageintacctsdk.apis.reimbursements', 'sageintacctsdk.apis.revenue_recognition_schedule_entries', 'sageintacctsdk.apis.revenue_recognition_schedules', 'sageintacctsdk.apis.savings_accounts', 'sageintacctsdk.apis.tasks', 'sageintacctsdk.apis.tax_details', 'sageintacctsdk.apis.tax_solutions', 'sageintacctsdk.apis.vendors', 'sageintacctsdk.exceptions', 'sageintacctsdk.sageintacctsdk']
IMPORT_CHECK = r"(?<![\w.])(?:sageintacctsdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAGEINTACCTSDK_HELP = [
    "# sageintacctsdk - مكتبة sageintacctsdk للغة APL",
]

_SAGEINTACCTSDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sageintacctsdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAGEINTACCTSDK_CONSTS:
        return SAGEINTACCTSDK_CONSTS[word]
    if word in SAGEINTACCTSDK_FUNCS:
        return SAGEINTACCTSDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAGEINTACCTSDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAGEINTACCTSDK_TOKEN.sub(_sageintacctsdk_replace, text)
