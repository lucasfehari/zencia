export type UserRole    = 'agency_admin' | 'agency_member' | 'client'
export type UserStatus  = 'active' | 'inactive' | 'pending'
export type TaskStatus  = 'todo' | 'in_progress' | 'review' | 'done' | 'blocked'
export type TaskPriority = 'low' | 'medium' | 'high' | 'urgent'
export type ProjectStatus = 'draft' | 'active' | 'paused' | 'completed' | 'cancelled'
export type ContractType  = 'fee' | 'project' | 'retainer'
export type InvoiceStatus = 'pending' | 'paid' | 'overdue' | 'cancelled'
export type ApprovalStatus = 'pending' | 'approved' | 'rejected'

export interface Agency {
  id: string
  name: string
  cnpj?: string
  contact_email: string
  phone?: string
  plan: string
  is_active: boolean
  created_at: string
}

export interface User {
  id: string
  name: string
  email: string
  role: UserRole
  status: UserStatus
  avatar_url?: string
  cost_per_hour?: string
  agency_id: string
  created_at: string
}

export interface Client {
  id: string
  agency_id: string
  name: string
  contact_person?: string
  contact_email?: string
  phone?: string
  status: 'active' | 'inactive' | 'prospect'
  notes?: string
  created_at: string
}

export interface Project {
  id: string
  agency_id: string
  client_id?: string
  contract_id?: string
  workflow_id?: string
  name: string
  description?: string
  start_date?: string
  end_date?: string
  status: ProjectStatus
  contract_value?: number
  created_at: string
}

export interface WorkflowStep {
  id: string
  workflow_id: string
  name: string
  order_index: number
  responsible_role?: string
  requires_client_approval: boolean
  color: string
}

export interface Workflow {
  id: string
  agency_id: string
  name: string
  description?: string
  is_template: boolean
  steps: WorkflowStep[]
  created_at: string
}

export interface Task {
  id: string
  project_id: string
  workflow_step_id?: string
  assigned_to_user_id?: string
  title: string
  description?: string
  briefing?: string
  status: TaskStatus
  priority: TaskPriority
  due_date?: string
  estimated_hours?: number
  checklist: ChecklistItem[]
  attachments: Attachment[]
  order_index: number
  created_at: string
}

export interface ChecklistItem {
  id: string
  text: string
  done: boolean
}

export interface Attachment {
  id: string
  name: string
  url: string
  size: number
  type: string
}

export interface Timesheet {
  id: string
  task_id: string
  user_id: string
  started_at: string
  ended_at?: string
  duration_minutes?: number
  description?: string
  is_billable: boolean
}

export interface Contract {
  id: string
  agency_id: string
  client_id: string
  type: ContractType
  value: number
  currency: string
  start_date: string
  end_date?: string
  recurrence_interval?: string
  status: string
  description?: string
  created_at: string
}

export interface Invoice {
  id: string
  agency_id: string
  client_id: string
  project_id?: string
  amount: number
  currency: string
  type: 'recurring' | 'one_time' | 'redo'
  due_date: string
  paid_date?: string
  status: InvoiceStatus
  notes?: string
  created_at: string
}

export interface Approval {
  id: string
  task_id: string
  client_id: string
  status: ApprovalStatus
  comments?: string
  version_number: number
  approval_date?: string
  token?: string
  assets: ApprovalAsset[]
  created_at: string
}

export interface ApprovalAsset {
  id: string
  approval_id: string
  file_url: string
  file_name: string
  file_type: string
  thumbnail_url?: string
  file_size?: number
}

export interface ProfitabilityData {
  client_id: string
  client_name: string
  contract_value: number
  total_hours_worked: number
  estimated_cost: number
  gross_profit: number
  profit_margin_percent: number
  tasks_count: number
}
