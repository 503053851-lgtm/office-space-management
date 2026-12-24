#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bilingual header/value normalization.

Scripts accept both Chinese and English CSV headers and cell values.
The canonical form inside each script is English; Chinese input is mapped here.
"""

# Chinese header -> English canonical header
FIELD_ALIASES = {
    # common
    '场地名称': 'site_name',
    '空间名称': 'space_name',
    '候选名称': 'candidate_name',
    'Site名称': 'site_name',
    '面积': 'area',
    '工位数': 'seats',
    '月租金': 'monthly_rent',
    '物业费': 'property_fee',
    '水电费': 'utilities',
    '其他成本': 'other_costs',
    '去年同期总成本': 'prior_year_cost',
    # lease ledger
    '空间编号': 'space_id',
    '租赁到期': 'lease_expiry',
    '押金金额': 'deposit_amount',
    '押金状态': 'deposit_status',
    # site comparison
    '位置评分': 'location_score',
    '位置评分(1-10)': 'location_score',
    '合规': 'compliant',
    '合规(是/否)': 'compliant',
    # inspection
    '巡检日期': 'inspection_date',
    '巡检项': 'inspection_item',
    '巡检结果': 'result',
    '问题描述': 'issue',
    '整改责任人': 'owner',
    '整改期限': 'due_date',
    '关联工单状态': 'work_order_status',
    # workstation
    '总工位数': 'total_seats',
    '已占用数': 'occupied_seats',
    '空间总成本': 'total_cost',
    # asset
    '资产名称': 'asset_name',
    '类别': 'category',
    '账面数量': 'book_qty',
    '实盘数量': 'actual_qty',
    '存放空间': 'location',
    # requirement
    '需求标题': 'title',
    '类型': 'type',
    '空间': 'space',
    '状态': 'status',
    '提报人': 'requester',
    # budget
    '年度预算': 'annual_budget',
    '已花费': 'spent',
    # people
    '姓名': 'name',
    '角色': 'role',
    '负责Site': 'responsible_site',
}

# Chinese cell value -> English canonical value
VALUE_ALIASES = {
    '是': 'yes',
    '否': 'no',
    '正常': 'normal',
    '发现问题': 'issue',
    '严重隐患': 'critical',
    '待处理': 'pending',
    '处理中': 'in_progress',
    '已完成': 'done',
    '缴纳': 'paid',
    '使用中': 'held',
    '退租验收': 'exit_inspection',
    '退还抵扣': 'refunded',
    '待审批': 'pending_approval',
    '审批中': 'in_review',
    '已取消': 'cancelled',
    '已批准': 'approved',
    '已通过': 'approved',
}


def normalize(row):
    """Map a CSV row's Chinese header keys to English canonical keys."""
    return {FIELD_ALIASES.get(k, k): v for k, v in row.items()}


def val(v):
    """Map a Chinese cell value to its English canonical form."""
    s = (v or '').strip()
    return VALUE_ALIASES.get(s, s)
