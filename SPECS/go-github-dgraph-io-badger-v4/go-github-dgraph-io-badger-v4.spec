# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           badger
%define go_import_path  github.com/dgraph-io/badger/v4

Name:           go-github-dgraph-io-badger-v4
Version:        4.9.6
Release:        %autorelease
Summary:        Implements an embeddable, simple and fast key-value database, written in pure Go
License:        Apache-2.0
URL:            https://github.com/dgraph-io/badger
#!RemoteAsset:  sha256:fbe88bfe023bc1e1a3c5bebe18103f9b381010d5e66f206272c8ab7f498e112c
Source0:        https://github.com/dgraph-io/badger/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestProtosRegenerate needs protoc; vet rejects non-constant format strings.
BuildOption(check):  -vet=off -skip ^TestProtosRegenerate$

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/dgraph-io/ristretto/v2)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/contrib/zpages)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)

Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/dgraph-io/ristretto/v2)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/google/flatbuffers)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/spf13/cobra)
Requires:       go(go.opentelemetry.io/contrib/zpages)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)

%description
BadgerDB is an embeddable, persistent and fast key-value (KV) database
written in pure Go. It is the underlying database for Dgraph
(https://github.com/dgraph-io/dgraph), a fast, distributed graph
database. It's meant to be a performant alternative to non-Go-based key-
value stores like RocksDB.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
