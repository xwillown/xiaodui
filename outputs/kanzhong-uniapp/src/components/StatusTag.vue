<template>
  <text class="tag" :class="tone">{{ label }}</text>
</template>

<script setup lang="ts">
const props = defineProps<{ status?: string; text?: string }>()

const map: Record<string, { label: string; tone: string }> = {
  collecting: { label: '征集中', tone: 'red' },
  price_voting: { label: '价格投票', tone: 'orange' },
  live_preview: { label: '直播预告', tone: 'purple' },
  draft: { label: '草稿', tone: 'gray' },
  submitted: { label: '待审核', tone: 'orange' },
  pending: { label: '待审核', tone: 'orange' },
  approved: { label: '已通过', tone: 'green' },
  rejected: { label: '已驳回', tone: 'gray' },
  supplement: { label: '需补充', tone: 'purple' },
  shipped: { label: '已发放', tone: 'green' },
  progressing: { label: '进行中', tone: 'orange' },
  unlocked: { label: '已获得', tone: 'green' },
  locked: { label: '待解锁', tone: 'gray' }
}

const hit = map[props.status || ''] || { label: props.text || props.status || '进行中', tone: 'gray' }
const label = props.text || hit.label
const tone = hit.tone
</script>

<style scoped>
.tag {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44rpx;
  padding: 0 16rpx;
  border-radius: 999rpx;
  font-size: 22rpx;
  font-weight: 850;
}
.red { background: #fff0ef; color: #ef4f52; }
.orange { background: #fff3df; color: #d9821f; }
.green { background: #e9f7e4; color: #399842; }
.purple { background: #f1ecff; color: #7250a5; }
.gray { background: #f0eeee; color: #73787d; }
</style>
