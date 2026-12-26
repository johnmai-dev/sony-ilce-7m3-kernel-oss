/* 2024-05-13: File added by Sony Group Corporation */
#ifndef _TRACE_TRAP_H
#define _TRACE_TRAP_H

#include <linux/tracepoint.h>

DECLARE_TRACE(trap_entry,
	TP_PROTO(struct pt_regs *regs, long id),
	TP_ARGS(regs, id));
DECLARE_TRACE_NOARGS(trap_exit);

#endif
