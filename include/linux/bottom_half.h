#ifndef _LINUX_BH_H
#define _LINUX_BH_H

extern void local_bh_disable(void);
extern void _local_bh_enable(void);
extern void local_bh_enable(void);
extern void local_bh_enable_ip(unsigned long ip);
#ifdef CONFIG_EJ_NO_SOFTIRQ_CALL
extern void local_bh_enable_wup(void);
#endif

#endif /* _LINUX_BH_H */
