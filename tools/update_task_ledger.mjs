import fs from 'node:fs';

const rows = [
  { id: "P0-1b", status: "Arena自报", sha: "c67f303", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P0-2b", status: "Arena自报", sha: "4e27fdb", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P0-3b", status: "Arena自报", sha: "4f126dc", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P0-4b", status: "Arena自报", sha: "faa2d73", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P0-5b", status: "Arena自报", sha: "75339a5", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P0-6b", status: "Arena自报", sha: "0406dd9", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P0-7b", status: "Arena自报", sha: "4a1948a", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P1-1",  status: "Arena自报", sha: "1f6918a", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "F1",    status: "Arena自报", sha: "0fb68fc", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "F2",    status: "Arena自报", sha: "2fc6d00", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "F3",    status: "未做",     sha: "",        self: "未做",     ind_ver: "待核", ind_date: "待核" },
  { id: "F4-F5", status: "Arena自报", sha: "de7ad3d", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "F6",    status: "部分",     sha: "",        self: "部分",     ind_ver: "待核", ind_date: "待核" },
  { id: "F7",    status: "部分",     sha: "",        self: "部分",     ind_ver: "待核", ind_date: "待核" },
  { id: "F8",    status: "Arena自报", sha: "6bf083f", self: "Arena自报", ind_ver: "待核", ind_date: "待核" },
  { id: "P1-A",  status: "部分",     sha: "",        self: "部分",     ind_ver: "待核", ind_date: "待核" },
  { id: "P1-B",  status: "未做",     sha: "",        self: "未做",     ind_ver: "待核", ind_date: "待核" },
  { id: "P1-E",  status: "部分",     sha: "ae0183a", self: "部分",     ind_ver: "待核", ind_date: "待核" },
  { id: "P1-F",  status: "未做",     sha: "",        self: "未做",     ind_ver: "待核", ind_date: "待核" },
  { id: "WP0",   status: "未做",     sha: "",        self: "未做",     ind_ver: "待核", ind_date: "待核" },
  { id: "V1",    status: "未做",     sha: "",        self: "未做",     ind_ver: "待核", ind_date: "待核" },
  { id: "V2",    status: "未做",     sha: "",        self: "未做",     ind_ver: "待核", ind_date: "待核" },
  { id: "V3",    status: "部分",     sha: "ae0183a", self: "部分",     ind_ver: "待核", ind_date: "待核" }
];

let csv = "task_id,status,commit_sha,self_reported,independent_verifier,independent_date\n";
for (const r of rows) {
  csv += `${r.id},${r.status},${r.sha},${r.self},${r.ind_ver},${r.ind_date}\n`;
}

fs.writeFileSync("docs/LAUNCH_AUDIT/task_ledger.csv", csv, "utf8");
console.log("✓ Updated docs/LAUNCH_AUDIT/task_ledger.csv with T1 and T2!");
