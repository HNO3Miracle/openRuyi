# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           neffos
%define go_import_path  github.com/kataras/neffos

Name:           go-github-kataras-neffos
Version:        0.0.24
Release:        %autorelease
Summary:        Is a cross-platform real-time framework with an expressive, elegant API, written in Go
License:        MIT
URL:            https://github.com/kataras/neffos
#!RemoteAsset:  sha256:b8b513f1800221243651908932ffb94d9270c9631fcf0d0c630c25f0a30bf245
Source0:        https://github.com/kataras/neffos/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects some test code; keep the tests enabled with vet disabled.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gobwas/ws)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/websocket)
BuildRequires:  go(github.com/mediocregopher/radix/v3)
BuildRequires:  go(github.com/nats-io/nats.go)
BuildRequires:  go(golang.org/x/sync)

Requires:       go(github.com/gobwas/ws)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/mediocregopher/radix/v3)
Requires:       go(github.com/nats-io/nats.go)

%description
Neffos is a cross-platform real-time framework with an expressive,
elegant
API written in Go (https://go.dev). Neffos eases common tasks needed in
real-time backend and frontend applications, such as:

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
