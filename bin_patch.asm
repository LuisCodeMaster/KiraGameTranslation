.nds

.open "data/repack/arm9.bin",0x02000000
  .org 0x0208821c
  .area 0xc0
    FONT_DATA:
    .import "data/font_data.bin",0,0x5f
    .align

    GET_CHAR_WIDTH:
    ;Check if the character is ASCII
    cmp r14,0x0
    addlt r2,r2,6
    blt GET_CHAR_WIDTH_RETURN
    cmp r14,0x7f
    addgt r2,r2,6
    bgt GET_CHAR_WIDTH_RETURN
    ;Add to r2 the width of the character in r14
    push {r0}
    ldr r0,=FONT_DATA
    add r0,r0,r14
    sub r0,r0,0x20
    ldrb r0,[r0]
    add r2,r2,r0
    pop {r0}
    b GET_CHAR_WIDTH_RETURN

    ;Divide the max line width by 6
    ;((A * 0xaaab) >> 16) >> 2
    SET_LINE_WIDTH:
    ldr r0,[r4]
    ldr r1,=0xaaab
    mul r0,r0,r1
    lsr r0,r0,16
    lsr r0,r0,2
    str r0,[r4]
    mov r0,0x1
    b SET_LINE_WIDTH_RETURN
    .pool
  .endarea

  .org 0x02021568
    ;add r2,r2,0x1
    b GET_CHAR_WIDTH
    GET_CHAR_WIDTH_RETURN:

  .org 0x0202157c
    ;mov r0,0x1
    b SET_LINE_WIDTH
    SET_LINE_WIDTH_RETURN:

  .include "data/centering.asm"

  ;Redirect all error codes to the first one: WH_SYSSTATE_STOP
  REPLACEMENT equ 0x02087b58

  .org 0x0208811c
  .area 0xec
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
  .endarea

  ; Redirect some more strings
  .org 0x0201d4ac
  .area 0x10
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
  .endarea

  .org 0x0201d668
    .dw REPLACEMENT
    .skip 4
    .dw REPLACEMENT

  .org 0x0201d708
    .dw REPLACEMENT

  .org 0x0201d788
    .dw REPLACEMENT

  .org 0x0201db4c
    .dw REPLACEMENT
    .skip 4
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT

  .org 0x0201dc40
    .dw REPLACEMENT

  .org 0x0201dcf8
    .dw REPLACEMENT

  .org 0x0201dd90
    .dw REPLACEMENT

  .org 0x0201def4
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT

  .org 0x0201e0a4
    .dw REPLACEMENT
    .skip 4
    .dw REPLACEMENT
    .dw REPLACEMENT

  .org 0x0201e508
    .dw REPLACEMENT

  .org 0x0201e588
    .dw REPLACEMENT

  .org 0x0201e870
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT

  .org 0x0201e96c
    .dw REPLACEMENT
    .dw REPLACEMENT
    .skip 4
    .dw REPLACEMENT

  .org 0x0201ea14
    .dw REPLACEMENT

  .org 0x0201eb20
    .dw REPLACEMENT
    .dw REPLACEMENT

  .org 0x0201db54
  .area 0x10
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
  .endarea

  .org 0x0201dc40
    .dw REPLACEMENT

  .org 0x0201dcf8
    .dw REPLACEMENT

  .org 0x0201dd90
    .dw REPLACEMENT

  .org 0x0201def4
  .area 0xc
    .dw REPLACEMENT
    .dw REPLACEMENT
    .dw REPLACEMENT
  .endarea

  .org 0x0208692c
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT
    .skip 8
    .dw REPLACEMENT

  ; Rota por resultado (capitulo.py): um capítulo novo liga o contador 14 antes do Kira Game. Todas as derrotas
  ; da tela de resultado passam por 0x020488d0 (o contador 1 diz se o jogador venceu). Com o contador 14 ligado,
  ; em vez da tela de tentar de novo, o contador 15 vira 1 e a história segue para a parte B, que escolhe as
  ; cenas pelo contador 15. Sem o contador 14, nada muda.
  .org 0x020488d0
    b RESULT_HOOK
    RESULT_HOOK_RETURN:

  .org 0x02087e00
  .area 0x60
    RESULT_HOOK:
    ldr r1,=0x020b43b0      ; contadores do roteiro (16)
    ldr r2,[r1,0x38]        ; contador 14: rota por resultado ligada?
    cmp r2,0x1
    ldrne r0,[r5,0x88]      ; não: a instrução trocada e a derrota normal (tentar de novo)
    bne RESULT_HOOK_RETURN
    str r2,[r1,0x3c]        ; contador 15 = 1 (derrota)
    mov r2,0x0
    str r2,[r1,0x38]        ; desliga o contador 14
    b 0x02048e10            ; próxima cena: a história (sem maçã)
    .pool
  .endarea

  ; Capítulo novo com cartão de outro capítulo: o jogo escolhe o roteiro pelo contador 0, que também escolhe o
  ; cartão de condições. Com o contador 13 (lugar do capítulo + 1, posto por capitulo.py), o roteiro carregado
  ; (antes e depois do Kira Game) é o do lugar certo. Sem o contador 13, nada muda.
  .org 0x02046960
    b STORY_INDEX_HOOK
    STORY_INDEX_RETURN:

  .org 0x02087e60
  .area 0x20
    STORY_INDEX_HOOK:
    ldr lr,[r1]             ; contador 0 (a instrução trocada)
    ldr r2,[r1,0x34]        ; contador 13
    cmp r2,0x0
    subne lr,r2,0x1
    b STORY_INDEX_RETURN
  .endarea
.close
