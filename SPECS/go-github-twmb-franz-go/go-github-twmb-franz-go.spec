# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/twmb/franz-go

%global go_submodules %{expand:
github.com/twmb/franz-go 1.21.2
github.com/twmb/franz-go/pkg/kadm 1.18.0
github.com/twmb/franz-go/pkg/kmsg 1.13.1+git20261213.8268a5d
github.com/twmb/franz-go/pkg/sasl/kerberos 1.1.0+git20261213.8268a5d
github.com/twmb/franz-go/pkg/sr 1.7.0+git20261213.8268a5d
github.com/twmb/franz-go/plugin/kgmetrics 1.0.0+git20261213.8268a5d
github.com/twmb/franz-go/plugin/klogr 1.0.0+git20261213.8268a5d
github.com/twmb/franz-go/plugin/klogrus 1.1.0+git20261213.8268a5d
github.com/twmb/franz-go/plugin/kotel 1.6.0+git20261213.8268a5d
github.com/twmb/franz-go/plugin/kphuslog 1.0.0+git20261213.8268a5d
github.com/twmb/franz-go/plugin/kprom 1.4.0
github.com/twmb/franz-go/plugin/kslog 1.0.0
github.com/twmb/franz-go/plugin/kvictoria 1.1.0
github.com/twmb/franz-go/plugin/kzap 1.1.2
github.com/twmb/franz-go/plugin/kzerolog 1.0.1
github.com/twmb/franz-go/pkg/kfake 0+git20261213.8268a5d
}

# These tests need a running Kafka broker, or miss test data in the module ZIP.
%global go_test_exclude github.com/twmb/franz-go/pkg/kgo github.com/twmb/franz-go/pkg/sr/srfake

Name:           go-github-twmb-franz-go
Version:        1.21.2
Release:        %autorelease
Summary:        Kafka client library for Go
License:        BSD-3-Clause
URL:            https://github.com/twmb/franz-go
# Module: github.com/twmb/franz-go@v1.21.2
#!RemoteAsset:  sha256:44667ee819fcc7b1a833353976a647b25ebf3903ba2273d9da855ee5ef6fb792
Source0:        https://proxy.golang.org/github.com/twmb/franz-go/@v/v1.21.2.zip#/module-0-v1.21.2.zip
# Module: github.com/twmb/franz-go/pkg/kadm@v1.18.0
#!RemoteAsset:  sha256:b1127550e3de25153a8171eb07d4e12b63612f1baef0ae1191fe9e7023223561
Source1:        https://proxy.golang.org/github.com/twmb/franz-go/pkg/kadm/@v/v1.18.0.zip#/module-1-v1.18.0.zip
# Module: github.com/twmb/franz-go/pkg/kmsg@v1.13.2-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:a53574f59d7f534c1ec28cbae2f763f5a1f931bcdeb3aa785229d57aaf277d07
Source2:        https://proxy.golang.org/github.com/twmb/franz-go/pkg/kmsg/@v/v1.13.2-0.20260515175617-8268a5d078c0.zip#/module-2-v1.13.2-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/pkg/sasl/kerberos@v1.1.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:c0de61dbc9a0ba2a2bc866460b0fb0a37184132f93175f34e1b9cc33494f28c1
Source3:        https://proxy.golang.org/github.com/twmb/franz-go/pkg/sasl/kerberos/@v/v1.1.1-0.20260515175617-8268a5d078c0.zip#/module-3-v1.1.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/pkg/sr@v1.7.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:502f0001ee97449013f4be452ddcfb1f8104057419111def307caaace1ddb53b
Source4:        https://proxy.golang.org/github.com/twmb/franz-go/pkg/sr/@v/v1.7.1-0.20260515175617-8268a5d078c0.zip#/module-4-v1.7.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/plugin/kgmetrics@v1.0.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:c16dc81f6faf4d4ecd6d9286c0417de6fa00f8722979e6c03b4638a269a85cb4
Source5:        https://proxy.golang.org/github.com/twmb/franz-go/plugin/kgmetrics/@v/v1.0.1-0.20260515175617-8268a5d078c0.zip#/module-5-v1.0.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/plugin/klogr@v1.0.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:941c6084008b6d4dfe4fd736402430374f1a8bf9d60bc362727af6f5afde1f26
Source6:        https://proxy.golang.org/github.com/twmb/franz-go/plugin/klogr/@v/v1.0.1-0.20260515175617-8268a5d078c0.zip#/module-6-v1.0.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/plugin/klogrus@v1.1.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:decebad9af1bd07e0438ac51e9b3b04f8d9b88ac2fa09f9ec671e5d89c3827ed
Source7:        https://proxy.golang.org/github.com/twmb/franz-go/plugin/klogrus/@v/v1.1.1-0.20260515175617-8268a5d078c0.zip#/module-7-v1.1.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/plugin/kotel@v1.6.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:0158c5982f6f65ff0468c1b06612707f1e15077db472f86a570cb73b206e7c09
Source8:        https://proxy.golang.org/github.com/twmb/franz-go/plugin/kotel/@v/v1.6.1-0.20260515175617-8268a5d078c0.zip#/module-8-v1.6.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/plugin/kphuslog@v1.0.1-0.20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:538612b3fe44ecbe1884c202af64d2dca925423bde2b9961559e5a3ad374f145
Source9:        https://proxy.golang.org/github.com/twmb/franz-go/plugin/kphuslog/@v/v1.0.1-0.20260515175617-8268a5d078c0.zip#/module-9-v1.0.1-0.20260515175617-8268a5d078c0.zip
# Module: github.com/twmb/franz-go/plugin/kprom@v1.4.0
#!RemoteAsset:  sha256:f32c58c21ed1703950ad2d996ea7bab9eb44e6abb87346be0d198f376af608da
Source10:       https://proxy.golang.org/github.com/twmb/franz-go/plugin/kprom/@v/v1.4.0.zip#/module-10-v1.4.0.zip
# Module: github.com/twmb/franz-go/plugin/kslog@v1.0.0
#!RemoteAsset:  sha256:968547063342b11f1c0774cd6642b1e543856db6c64dde9e2e3e52bc086ee43e
Source11:       https://proxy.golang.org/github.com/twmb/franz-go/plugin/kslog/@v/v1.0.0.zip#/module-11-v1.0.0.zip
# Module: github.com/twmb/franz-go/plugin/kvictoria@v1.1.0
#!RemoteAsset:  sha256:862213ffca91024f62468c40ec3db6679cb5a479e190eda24962f59c3ded88fd
Source12:       https://proxy.golang.org/github.com/twmb/franz-go/plugin/kvictoria/@v/v1.1.0.zip#/module-12-v1.1.0.zip
# Module: github.com/twmb/franz-go/plugin/kzap@v1.1.2
#!RemoteAsset:  sha256:4bf633b33492c1a479e765b21ff024666f6990f86c5fffc0559878e2b9bb22ee
Source13:       https://proxy.golang.org/github.com/twmb/franz-go/plugin/kzap/@v/v1.1.2.zip#/module-13-v1.1.2.zip
# Module: github.com/twmb/franz-go/plugin/kzerolog@v1.0.1
#!RemoteAsset:  sha256:a73a471cec8a425fccc0d8a1917b65cc4103c562f853fca1e81b60cc83513913
Source14:       https://proxy.golang.org/github.com/twmb/franz-go/plugin/kzerolog/@v/v1.0.1.zip#/module-14-v1.0.1.zip
# Module: github.com/twmb/franz-go/pkg/kfake@v0.0.0-20260515175617-8268a5d078c0
#!RemoteAsset:  sha256:097a5d73b9b599309b5d3ac3d3b7ba2415fcac33024d940f15efe14ff36139ee
Source15:       https://proxy.golang.org/github.com/twmb/franz-go/pkg/kfake/@v/v0.0.0-20260515175617-8268a5d078c0.zip#/module-15-v0.0.0-20260515175617-8268a5d078c0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Align the kotel test with the semantic conventions used by its implementation.
# https://github.com/twmb/franz-go/commit/d912a2c5b2db006c3606c0b98fd1a7a6b3b94979
Patch1000:      1000-align-kotel-test-semantic-conventions.patch

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/VictoriaMetrics/metrics)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/logr/funcr)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8/client)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8/gssapi)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8/messages)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8/types)
BuildRequires:  go(github.com/klauspost/compress/s2)
BuildRequires:  go(github.com/klauspost/compress/zstd)
BuildRequires:  go(github.com/phuslu/log)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus/collectors)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus/promauto)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus/promhttp)
BuildRequires:  go(github.com/prometheus/client_model/go)
BuildRequires:  go(github.com/rcrowley/go-metrics)
BuildRequires:  go(github.com/rs/zerolog)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/sirupsen/logrus/hooks/test)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/metric/noop)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata/metricdatatest)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.12.0)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.18.0)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/crypto/pbkdf2)

# The module root holds no Go files, so the macro cannot generate this one.
Provides:       go(github.com/twmb/franz-go) = 1.21.2

Requires:       go(github.com/VictoriaMetrics/metrics)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/jcmturner/gokrb5/v8/client)
Requires:       go(github.com/jcmturner/gokrb5/v8/gssapi)
Requires:       go(github.com/jcmturner/gokrb5/v8/messages)
Requires:       go(github.com/jcmturner/gokrb5/v8/types)
Requires:       go(github.com/klauspost/compress/s2)
Requires:       go(github.com/klauspost/compress/zstd)
Requires:       go(github.com/phuslu/log)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/prometheus/client_golang/prometheus)
Requires:       go(github.com/prometheus/client_golang/prometheus/collectors)
Requires:       go(github.com/prometheus/client_golang/prometheus/promauto)
Requires:       go(github.com/prometheus/client_golang/prometheus/promhttp)
Requires:       go(github.com/rcrowley/go-metrics)
Requires:       go(github.com/rs/zerolog)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.18.0)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/crypto/pbkdf2)

%description
Franz-go is a Kafka client library for Go. This package bundles its root
module, public package modules, Kerberos support, and logging, metrics, and
tracing plugins from one repository snapshot.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
