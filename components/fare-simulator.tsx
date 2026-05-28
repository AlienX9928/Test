"use client"

import { useState } from "react"
import { Calculator, MapPin, Navigation, Phone, AlertTriangle } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"

const WHATSAPP = "5561992129737"

const servicos = [
  { value: "terra", label: "Estrada de Terra", preco: 17 },
  { value: "asfalto", label: "Asfalto", preco: 12 },
]

const periodos = [
  { value: "seg-sex-dia", label: "Seg a Sex (08h-18h)", precoTerra: 17, precoAsfalto: 12 },
  { value: "seg-sex-noite", label: "Seg a Sex (18h-08h)", precoTerra: 20, precoAsfalto: 15 },
  { value: "fds-feriado", label: "Sab/Dom/Feriado (18h-08h)", precoTerra: 20, precoAsfalto: 15 },
]

export function FareSimulator() {
  const [origem, setOrigem] = useState("")
  const [destino, setDestino] = useState("")
  const [distancia, setDistancia] = useState("")
  const [servico, setServico] = useState<string>("")
  const [periodo, setPeriodo] = useState<string>("")

  const distanciaNum = parseFloat(distancia.replace(",", ".")) || 0
  const periodoSelecionado = periodos.find((p) => p.value === periodo)
  const precoBase = servico === "terra" 
    ? (periodoSelecionado?.precoTerra || 17)
    : (periodoSelecionado?.precoAsfalto || 12)
  
  const kmAdicional = distanciaNum > 1 ? distanciaNum - 1 : 0
  const valorAdicional = kmAdicional * 5
  const valorEstimado = precoBase + valorAdicional

  const canCalculate = servico && periodo && distanciaNum > 0
  const canSend = origem.trim() && destino.trim() && servico && periodo

  function gerarMensagem(): string {
    const servicoLabel = servicos.find((s) => s.value === servico)?.label || servico
    const periodoLabel = periodos.find((p) => p.value === periodo)?.label || periodo

    let mensagem = `Ola, Bruno!

Gostaria de solicitar uma corrida *fora de Sao Sebastiao-DF*.

*Origem:* ${origem}
*Destino:* ${destino}
*Tipo de via:* ${servicoLabel}
*Periodo:* ${periodoLabel}`

    if (distanciaNum > 0) {
      mensagem += `
*Distancia estimada:* ${distanciaNum.toFixed(1)} km
*Valor estimado:* R$ ${valorEstimado.toFixed(2)}`
    }

    mensagem += `

Aguardo confirmacao do valor. Obrigado!`

    return mensagem
  }

  const handleSend = () => {
    if (!canSend) return
    const mensagem = gerarMensagem()
    const url = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(mensagem)}`
    window.open(url, "_blank")
  }

  return (
    <Card className="border-border/60 bg-card">
      <CardHeader className="space-y-2 pb-4">
        <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/15 text-primary">
          <Calculator className="h-5 w-5" />
        </div>
        <div>
          <p className="text-xs font-medium uppercase tracking-wider text-muted-foreground">
            Simulador de Tarifa
          </p>
          <p className="text-xl font-bold">Viagens Fora de Sao Sebastiao</p>
        </div>
      </CardHeader>
      <CardContent className="space-y-5">
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="space-y-2">
            <Label htmlFor="origem" className="flex items-center gap-2 text-sm">
              <MapPin className="h-4 w-4 text-primary" />
              Onde voce esta (origem)
            </Label>
            <Input
              id="origem"
              placeholder="Ex: Taguatinga, Plano Piloto..."
              value={origem}
              onChange={(e) => setOrigem(e.target.value)}
              className="border-border bg-background"
            />
          </div>
          <div className="space-y-2">
            <Label htmlFor="destino" className="flex items-center gap-2 text-sm">
              <Navigation className="h-4 w-4 text-primary" />
              Para onde vai (destino)
            </Label>
            <Input
              id="destino"
              placeholder="Ex: Aguas Claras, Gama..."
              value={destino}
              onChange={(e) => setDestino(e.target.value)}
              className="border-border bg-background"
            />
          </div>
        </div>

        <div className="space-y-2">
          <Label htmlFor="distancia" className="text-sm">
            Distancia aproximada (km) - opcional
          </Label>
          <Input
            id="distancia"
            type="text"
            inputMode="decimal"
            placeholder="Ex: 15"
            value={distancia}
            onChange={(e) => setDistancia(e.target.value)}
            className="border-border bg-background"
          />
          <p className="text-xs text-muted-foreground">
            Se nao souber, deixe em branco. O Bruno confirmara o valor.
          </p>
        </div>

        <div className="space-y-3">
          <Label className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
            Tipo de Via
          </Label>
          <RadioGroup value={servico} onValueChange={setServico} className="grid grid-cols-2 gap-3">
            {servicos.map((s) => (
              <Label
                key={s.value}
                htmlFor={`sim-${s.value}`}
                className={`flex cursor-pointer items-center justify-center gap-2 rounded-lg border p-3 text-center transition ${
                  servico === s.value
                    ? "border-primary bg-primary/10 text-foreground"
                    : "border-border bg-background hover:border-primary/50"
                }`}
              >
                <RadioGroupItem value={s.value} id={`sim-${s.value}`} className="sr-only" />
                <span className="text-sm font-medium">{s.label}</span>
              </Label>
            ))}
          </RadioGroup>
        </div>

        <div className="space-y-3">
          <Label className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
            Periodo
          </Label>
          <RadioGroup value={periodo} onValueChange={setPeriodo} className="grid gap-2 sm:grid-cols-3">
            {periodos.map((p) => (
              <Label
                key={p.value}
                htmlFor={`sim-${p.value}`}
                className={`flex cursor-pointer items-center justify-center rounded-lg border p-3 text-center transition ${
                  periodo === p.value
                    ? "border-primary bg-primary/10 text-foreground"
                    : "border-border bg-background hover:border-primary/50"
                }`}
              >
                <RadioGroupItem value={p.value} id={`sim-${p.value}`} className="sr-only" />
                <span className="text-xs font-medium">{p.label}</span>
              </Label>
            ))}
          </RadioGroup>
        </div>

        {canCalculate && (
          <div className="rounded-xl border border-primary/40 bg-primary/10 p-4">
            <p className="text-xs uppercase tracking-wider text-muted-foreground">Valor Estimado</p>
            <p className="mt-1 text-3xl font-extrabold text-primary">
              R$ {valorEstimado.toFixed(2)}
            </p>
            <div className="mt-2 space-y-1 text-xs text-muted-foreground">
              <p>Base: R$ {precoBase.toFixed(2)}</p>
              {kmAdicional > 0 && (
                <p>+ {kmAdicional.toFixed(1)} km adicionais: R$ {valorAdicional.toFixed(2)}</p>
              )}
            </div>
          </div>
        )}

        <div className="flex items-start gap-2 rounded-lg border border-primary/30 bg-primary/5 p-3">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-primary" />
          <p className="text-xs leading-relaxed text-muted-foreground">
            <strong className="text-primary">Aviso:</strong> Os valores base sao de Sao Sebastiao-DF. Para corridas
            fora desta area, o valor final sera confirmado pelo Bruno. Acima de 1 km, acrescenta R$ 5,00/km.
          </p>
        </div>

        <Button
          className="w-full bg-primary text-primary-foreground hover:bg-primary/90"
          onClick={handleSend}
          disabled={!canSend}
        >
          <Phone className="h-4 w-4" />
          Enviar no WhatsApp
        </Button>
      </CardContent>
    </Card>
  )
}
